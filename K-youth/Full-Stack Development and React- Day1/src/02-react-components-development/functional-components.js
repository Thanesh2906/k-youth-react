// Functional Components Examples - Modern React Approach

import React, { useState, useEffect, useRef } from "react";

// 1. Simple Functional Component
const SimpleComponent = () => {
  return (
    <div>
      <h3>Simple Functional Component</h3>
      <p>This is a basic functional component without state.</p>
    </div>
  );
};

// 2. Functional Component with State (useState Hook)
const CounterComponent = () => {
  const [count, setCount] = useState(0);
  const [message, setMessage] = useState("Click the button!");

  const increment = () => {
    setCount(count + 1);
    setMessage(`Button clicked ${count + 1} times!`);
  };

  return (
    <div style={{ border: "1px solid #ccc", padding: "15px", margin: "10px" }}>
      <h3>Counter Component with State</h3>
      <p>Count: {count}</p>
      <p>{message}</p>
      <button onClick={increment}>Increment</button>
      <button onClick={() => setCount(0)}>Reset</button>
    </div>
  );
};

// 3. Functional Component with Side Effects (useEffect Hook)
const DataFetcherComponent = () => {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    // Simulate API call
    const fetchData = async () => {
      try {
        setLoading(true);
        // Simulate network delay
        await new Promise((resolve) => setTimeout(resolve, 1000));

        // Simulate data
        const mockData = {
          id: 1,
          name: "Sample Data",
          description: "This is mock data from useEffect",
        };

        setData(mockData);
        setError(null);
      } catch (err) {
        setError("Failed to fetch data");
        setData(null);
      } finally {
        setLoading(false);
      }
    };

    fetchData();
  }, []); // Empty dependency array means this runs once on mount

  if (loading) return <div>Loading...</div>;
  if (error) return <div style={{ color: "red" }}>Error: {error}</div>;

  return (
    <div style={{ border: "1px solid #ccc", padding: "15px", margin: "10px" }}>
      <h3>Data Fetcher Component</h3>
      <p>ID: {data?.id}</p>
      <p>Name: {data?.name}</p>
      <p>Description: {data?.description}</p>
    </div>
  );
};

// 4. Functional Component with useRef Hook
const InputFocusComponent = () => {
  const inputRef = useRef(null);
  const [inputValue, setInputValue] = useState("");

  const focusInput = () => {
    inputRef.current?.focus();
  };

  const clearInput = () => {
    setInputValue("");
    inputRef.current?.focus();
  };

  return (
    <div style={{ border: "1px solid #ccc", padding: "15px", margin: "10px" }}>
      <h3>Input Focus Component (useRef)</h3>
      <input
        ref={inputRef}
        type="text"
        value={inputValue}
        onChange={(e) => setInputValue(e.target.value)}
        placeholder="Type something..."
      />
      <div>
        <button onClick={focusInput}>Focus Input</button>
        <button onClick={clearInput}>Clear & Focus</button>
      </div>
      <p>Current value: {inputValue}</p>
    </div>
  );
};

// 5. Functional Component with Multiple State Variables
const UserProfileComponent = () => {
  const [user, setUser] = useState({
    name: "",
    email: "",
    age: "",
  });
  const [isEditing, setIsEditing] = useState(false);

  const handleInputChange = (field, value) => {
    setUser((prevUser) => ({
      ...prevUser,
      [field]: value,
    }));
  };

  const toggleEdit = () => {
    setIsEditing(!isEditing);
  };

  const saveProfile = () => {
    // Simulate save operation
    console.log("Saving profile:", user);
    setIsEditing(false);
    alert("Profile saved!");
  };

  return (
    <div style={{ border: "1px solid #ccc", padding: "15px", margin: "10px" }}>
      <h3>User Profile Component</h3>

      {isEditing ? (
        <div>
          <div>
            <label>Name: </label>
            <input
              type="text"
              value={user.name}
              onChange={(e) => handleInputChange("name", e.target.value)}
            />
          </div>
          <div>
            <label>Email: </label>
            <input
              type="email"
              value={user.email}
              onChange={(e) => handleInputChange("email", e.target.value)}
            />
          </div>
          <div>
            <label>Age: </label>
            <input
              type="number"
              value={user.age}
              onChange={(e) => handleInputChange("age", e.target.value)}
            />
          </div>
          <button onClick={saveProfile}>Save</button>
          <button onClick={toggleEdit}>Cancel</button>
        </div>
      ) : (
        <div>
          <p>Name: {user.name || "Not set"}</p>
          <p>Email: {user.email || "Not set"}</p>
          <p>Age: {user.age || "Not set"}</p>
          <button onClick={toggleEdit}>Edit Profile</button>
        </div>
      )}
    </div>
  );
};

// Main component that displays all examples
const FunctionalComponentsDemo = () => {
  return (
    <div>
      <h2>Functional Components Examples</h2>
      <SimpleComponent />
      <CounterComponent />
      <DataFetcherComponent />
      <InputFocusComponent />
      <UserProfileComponent />
    </div>
  );
};

export default FunctionalComponentsDemo;
export {
  SimpleComponent,
  CounterComponent,
  DataFetcherComponent,
  InputFocusComponent,
  UserProfileComponent,
};
