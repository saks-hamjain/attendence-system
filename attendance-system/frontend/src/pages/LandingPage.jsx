import React from 'react';
import { Link } from 'react-router-dom';

function LandingPage() {
  return (
    <div className="min-h-screen flex flex-col items-center justify-center bg-gradient-to-br from-blue-100 via-purple-100 to-pink-200">
      <div className="bg-white/80 shadow-xl rounded-2xl p-10 w-full max-w-lg flex flex-col items-center">
        <h1 className="text-5xl font-extrabold text-transparent bg-clip-text bg-gradient-to-r from-blue-600 via-purple-600 to-pink-500 mb-4 drop-shadow-lg">Attendance System</h1>
        <p className="mb-8 text-lg text-gray-700 font-medium text-center">Welcome! Choose your role to access personalized dashboards and features.</p>
        <div className="grid grid-cols-2 gap-6 w-full">
          <RoleCard to="/student" color="blue" icon={
            <svg className="w-8 h-8 text-blue-500" fill="none" stroke="currentColor" strokeWidth="2" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" d="M12 14l9-5-9-5-9 5 9 5z" /><path strokeLinecap="round" strokeLinejoin="round" d="M12 14l6.16-3.422A12.083 12.083 0 0112 21.5a12.083 12.083 0 01-6.16-10.922L12 14z" /></svg>
          }>Student</RoleCard>
          <RoleCard to="/teacher" color="green" icon={
            <svg className="w-8 h-8 text-green-500" fill="none" stroke="currentColor" strokeWidth="2" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" d="M8 17l4 4 4-4m-4-5v9" /></svg>
          }>Teacher</RoleCard>
          <RoleCard to="/admin" color="yellow" icon={
            <svg className="w-8 h-8 text-yellow-500" fill="none" stroke="currentColor" strokeWidth="2" viewBox="0 0 24 24"><circle cx="12" cy="12" r="3" /><path strokeLinecap="round" strokeLinejoin="round" d="M19.4 15a7 7 0 10-14.8 0" /></svg>
          }>Admin</RoleCard>
          <RoleCard to="/gov" color="purple" icon={
            <svg className="w-8 h-8 text-purple-500" fill="none" stroke="currentColor" strokeWidth="2" viewBox="0 0 24 24"><rect x="3" y="7" width="18" height="13" rx="2" /><path strokeLinecap="round" strokeLinejoin="round" d="M16 3v4M8 3v4" /></svg>
          }>Government</RoleCard>
        </div>
      </div>
      <footer className="mt-8 text-gray-500 text-sm">&copy; {new Date().getFullYear()} Attendance System. All rights reserved.</footer>
    </div>
  );
}

function RoleCard({ to, color, icon, children }) {
  const colorClasses = {
    blue: 'bg-blue-100 hover:bg-blue-200 border-blue-400',
    green: 'bg-green-100 hover:bg-green-200 border-green-400',
    yellow: 'bg-yellow-100 hover:bg-yellow-200 border-yellow-400',
    purple: 'bg-purple-100 hover:bg-purple-200 border-purple-400',
  };
  return (
    <Link to={to} className={`flex flex-col items-center justify-center p-6 rounded-xl border-2 shadow-md transition-all duration-200 cursor-pointer ${colorClasses[color]}`}
      style={{ minHeight: '120px' }}>
      {icon}
      <span className="mt-3 text-lg font-semibold text-gray-700">{children}</span>
    </Link>
  );
}

export default LandingPage;
