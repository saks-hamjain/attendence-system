import React from 'react';
import { ResponsiveContainer, LineChart, Line, XAxis, YAxis, Tooltip, CartesianGrid } from 'recharts';

const data = [
  { name: 'Jan', attendance: 95 },
  { name: 'Feb', attendance: 92 },
  { name: 'Mar', attendance: 97 },
];

function StudentDashboard() {
  return (
    <div className="p-4">
      <h1 className="text-2xl font-bold mb-4">Student Attendance Analytics</h1>
      <ResponsiveContainer width="100%" height={300}>
        <LineChart data={data}>
          <XAxis dataKey="name" />
          <YAxis />
          <Tooltip />
          <CartesianGrid stroke="#eee" strokeDasharray="5 5" />
          <Line type="monotone" dataKey="attendance" stroke="#8884d8" />
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
}

export default StudentDashboard;
