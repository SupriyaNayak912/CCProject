import React, { useEffect, useState } from 'react';
import axios from '../services/api';
import { 
  BarChart, Bar, XAxis, YAxis, Tooltip, CartesianGrid, 
  LineChart, Line, Legend, ResponsiveContainer 
} from 'recharts';

// A simple loading spinner component (you can style this better)
const Loader = () => (
  <div className="flex justify-center items-center h-64">
    <div className="animate-spin rounded-full h-16 w-16 border-t-2 border-b-2 border-[#06b6d4]"></div>
  </div>
);

const TeacherAnalytics = () => {
  const [submissionData, setSubmissionData] = useState([]);
  const [studentData, setStudentData] = useState([]);
  const [loading, setLoading] = useState(true); // 1. Add loading state
  const [error, setError] = useState(null);     // 2. Add error state

  useEffect(() => {
    setLoading(true); // Start loading
    setError(null);   // Clear previous errors
    
    axios.get('/analytics/teacher/')
      .then((res) => {
        setSubmissionData(res.data.submission_counts);
        setStudentData(res.data.student_performance);
      })
      .catch((err) => {
        console.error('Analytics fetch error:', err);
        setError('Failed to load analytics data. Please try again later.'); // Set a user-friendly error
      })
      .finally(() => {
        setLoading(false); // Stop loading
      });
  }, []);

  // 3. Show a loading state
  if (loading) {
    return (
      <div className="p-4">
        <h2 className="text-2xl font-bold mb-4 text-white">📊 Teacher Analytics Dashboard</h2>
        <Loader />
      </div>
    );
  }

  // 4. Show an error state
  if (error) {
    return (
      <div className="p-4">
        <h2 className="text-2xl font-bold mb-4 text-white">📊 Teacher Analytics Dashboard</h2>
        <div className="card text-center">
          <h3 className="text-xl font-semibold text-red-400">Something went wrong</h3>
          <p className="muted mt-2">{error}</p>
        </div>
      </div>
    );
  }
  
  // 5. Check for empty data *after* loading and no errors
  const noData = submissionData.length === 0 && studentData.length === 0;
  
  if (noData) {
    return (
      <div className="p-4">
        <h2 className="text-2xl font-bold mb-4 text-white">📊 Teacher Analytics Dashboard</h2>
        <div className="card text-center">
          <h3 className="text-xl font-semibold">No Data Available</h3>
          <p className="muted mt-2">There is no analytics data to display yet.</p>
        </div>
      </div>
    );
  }

  return (
    <div className="p-4 space-y-8">
      <h2 className="text-2xl font-bold mb-4 text-white">📊 Teacher Analytics Dashboard</h2>

      {/* Use a responsive grid for the charts */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">

        {/* 1️⃣ Submissions per Assignment */}
        <div className="card">
          <h3 className="text-xl font-semibold mb-4">Submissions per Assignment</h3>
          {/* Make chart responsive */}
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={submissionData}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="title" angle={-30} textAnchor="end" interval={0} height={70} />
              <YAxis />
              <Tooltip />
              <Legend />
              <Bar dataKey="total_submissions" fill="#06b6d4" />
            </BarChart>
          </ResponsiveContainer>
        </div>

        {/* 2️⃣ Student-wise Average Score */}
        <div className="card">
          <h3 className="text-xl font-semibold mb-4">Student Performance Trend</h3>
          {/* Make chart responsive */}
          <ResponsiveContainer width="100%" height={300}>
            <LineChart data={studentData}>
              <CartesianGrid strokeDasharray="3 3" />
              {/* Tilt labels to prevent overlap */}
              <XAxis dataKey="submission__student__username" angle={-30} textAnchor="end" interval={0} height={70} />
              <YAxis />
              <Tooltip />
              <Legend />
              <Line type="monotone" dataKey="avg_score" stroke="#06b6d4" strokeWidth={2} />
            </LineChart>
          </ResponsiveContainer>
        </div>
        
      </div>
    </div>
  );
};

export default TeacherAnalytics;