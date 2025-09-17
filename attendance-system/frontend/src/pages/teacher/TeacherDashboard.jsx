import React from 'react';
import { ResponsiveContainer, BarChart, Bar, XAxis, YAxis, Tooltip, CartesianGrid } from 'recharts';

const data = [
  { name: 'Class A', attendance: 90 },
  { name: 'Class B', attendance: 85 },
  { name: 'Class C', attendance: 98 },
];

function TeacherDashboard() {
  return (
    <div className="p-4">
      <h1 className="text-2xl font-bold mb-4">Teacher Analytics Dashboard</h1>
      <ResponsiveContainer width="100%" height={300}>
        <BarChart data={data}>
          <XAxis dataKey="name" />
          <YAxis />
          <Tooltip />
          <CartesianGrid stroke="#eee" strokeDasharray="5 5" />
          <Bar dataKey="attendance" fill="#82ca9d" />
        </BarChart>
      </ResponsiveContainer>
    </div>
  );
}

export default TeacherDashboard;
