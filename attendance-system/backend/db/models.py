from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Enum
from sqlalchemy.orm import relationship, declarative_base
import enum

Base = declarative_base()

class RoleEnum(enum.Enum):
    government = "government"
    admin = "admin"
    teacher = "teacher"
    student = "student"

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    username = Column(String, unique=True, nullable=False)
    email = Column(String, unique=True, nullable=False)
    password_hash = Column(String, nullable=False)
    role = Column(Enum(RoleEnum), nullable=False)
    is_active = Column(Boolean, default=True)
    totp_secret = Column(String, nullable=True)
    # Relationships
    student = relationship("Student", back_populates="user", uselist=False)
    teacher = relationship("Teacher", back_populates="user", uselist=False)
    admin = relationship("Admin", back_populates="user", uselist=False)
    government = relationship("Government", back_populates="user", uselist=False)

class Student(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    college_id = Column(Integer, ForeignKey("colleges.id"))
    user = relationship("User", back_populates="student")
    attendances = relationship("Attendance", back_populates="student")

class Teacher(Base):
    __tablename__ = "teachers"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    college_id = Column(Integer, ForeignKey("colleges.id"))
    user = relationship("User", back_populates="teacher")
    attendances = relationship("Attendance", back_populates="teacher")

class Admin(Base):
    __tablename__ = "admins"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    college_id = Column(Integer, ForeignKey("colleges.id"))
    user = relationship("User", back_populates="admin")

class Government(Base):
    __tablename__ = "governments"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    user = relationship("User", back_populates="government")

class College(Base):
    __tablename__ = "colleges"
    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True, nullable=False)
    admins = relationship("Admin", backref="college")
    teachers = relationship("Teacher", backref="college")
    students = relationship("Student", backref="college")
    timetables = relationship("Timetable", backref="college")

class Timetable(Base):
    __tablename__ = "timetables"
    id = Column(Integer, primary_key=True)
    college_id = Column(Integer, ForeignKey("colleges.id"))
    teacher_id = Column(Integer, ForeignKey("teachers.id"))
    course = Column(String, nullable=False)
    day = Column(String, nullable=False)
    start_time = Column(DateTime, nullable=False)
    end_time = Column(DateTime, nullable=False)
    teacher = relationship("Teacher")

class Attendance(Base):
    __tablename__ = "attendances"
    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    teacher_id = Column(Integer, ForeignKey("teachers.id"))
    timetable_id = Column(Integer, ForeignKey("timetables.id"))
    date = Column(DateTime, nullable=False)
    status = Column(String, nullable=False)  # present/absent
    correction_window_open = Column(Boolean, default=True)
    student = relationship("Student", back_populates="attendances")
    teacher = relationship("Teacher", back_populates="attendances")
    timetable = relationship("Timetable")
