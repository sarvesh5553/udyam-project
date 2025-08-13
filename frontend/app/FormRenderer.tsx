"use client";
import { useState } from "react";
import axios from "axios";

interface Field {
  name: string;
  label: string;
  type: string;
}

export default function FormRenderer({ fields }: { fields: Field[] }) {
  const [formData, setFormData] = useState<Record<string, string>>({});
  const [response, setResponse] = useState<string | null>(null);

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value,
    });
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      const res = await axios.post("http://127.0.0.1:8000/submit", formData);
      setResponse(res.data.message);
    } catch (err: any) {
      setResponse(err.response?.data?.detail || "Error submitting form");
    }
  };

  return (
    <form
      onSubmit={handleSubmit}
      className="max-w-lg mx-auto p-4 bg-white shadow rounded"
    >
      {fields.map((field) => (
        <div key={field.name} className="mb-4">
          <label className="block font-medium mb-1">{field.label}</label>
          <input
            name={field.name}
            type={field.type || "text"}
            onChange={handleChange}
            className="w-full border border-gray-300 rounded p-2"
          />
        </div>
      ))}
      <button
        type="submit"
        className="bg-blue-500 text-white px-4 py-2 rounded hover:bg-blue-600"
      >
        Submit
      </button>
      {response && <p className="mt-4 text-green-600">{response}</p>}
    </form>
  );
}
