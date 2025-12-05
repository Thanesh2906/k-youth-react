// Basic Props Examples - Understanding Props in React

import React from "react";

// 1. Simple Functional Component with Props
const Greeting = (props) => {
  return (
    <div>
      <h2>Hello, {props.name}!</h2>
      <p>You are {props.age} years old.</p>
    </div>
  );
};

// 2. Functional Component with Destructured Props
const UserCard = ({ name, email, role, isActive }) => {
  return (
    <div style={{ border: "1px solid #ccc", padding: "15px", margin: "10px" }}>
      <h3>{name}</h3>
      <p>Email: {email}</p>
      <p>Role: {role}</p>
      <p>Status: {isActive ? "Active" : "Inactive"}</p>
    </div>
  );
};

// 3. Class Component with Props
class ClassGreeting extends React.Component {
  render() {
    return (
      <div>
        <h2>Hello, {this.props.name}!</h2>
        <p>Welcome to {this.props.company}!</p>
      </div>
    );
  }
}

// 4. Component with Multiple Prop Types
const ProductCard = ({ product }) => {
  return (
    <div style={{ border: "1px solid #ddd", padding: "15px", margin: "10px" }}>
      <h3>{product.name}</h3>
      <p>Price: ${product.price}</p>
      <p>Category: {product.category}</p>
      <p>In Stock: {product.inStock ? "Yes" : "No"}</p>
      <p>Tags: {product.tags.join(", ")}</p>
    </div>
  );
};

// 5. Component with Conditional Rendering Based on Props
const StatusBanner = ({ type, message }) => {
  const styles = {
    success: {
      backgroundColor: "#d4edda",
      color: "#155724",
      border: "1px solid #c3e6cb",
    },
    error: {
      backgroundColor: "#f8d7da",
      color: "#721c24",
      border: "1px solid #f5c6cb",
    },
    warning: {
      backgroundColor: "#fff3cd",
      color: "#856404",
      border: "1px solid #ffeaa7",
    },
    info: {
      backgroundColor: "#d1ecf1",
      color: "#0c5460",
      border: "1px solid #bee5eb",
    },
  };

  return (
    <div
      style={{
        ...styles[type],
        padding: "10px",
        margin: "10px",
        borderRadius: "4px",
      }}
    >
      <strong>{type.toUpperCase()}: </strong>
      {message}
    </div>
  );
};

// 6. Component with Array Props
const TodoList = ({ todos, title }) => {
  return (
    <div style={{ border: "1px solid #ccc", padding: "15px", margin: "10px" }}>
      <h3>{title}</h3>
      <ul>
        {todos.map((todo, index) => (
          <li key={index} style={{ color: todo.completed ? "green" : "black" }}>
            {todo.text} {todo.completed ? "✓" : "○"}
          </li>
        ))}
      </ul>
    </div>
  );
};

// 7. Component with Boolean Props
const Button = ({ label, isPrimary, isDisabled, size }) => {
  const baseStyles = {
    padding: "10px 20px",
    border: "none",
    borderRadius: "4px",
    cursor: isDisabled ? "not-allowed" : "pointer",
    opacity: isDisabled ? 0.6 : 1,
  };

  const sizeStyles = {
    small: { padding: "5px 10px", fontSize: "12px" },
    medium: { padding: "10px 20px", fontSize: "14px" },
    large: { padding: "15px 30px", fontSize: "16px" },
  };

  const typeStyles = isPrimary
    ? { backgroundColor: "#007bff", color: "white" }
    : {
        backgroundColor: "#f8f9fa",
        color: "#212529",
        border: "1px solid #dee2e6",
      };

  return (
    <button
      style={{ ...baseStyles, ...sizeStyles[size], ...typeStyles }}
      disabled={isDisabled}
    >
      {label}
    </button>
  );
};

// 8. Component with Number Props
const ProgressBar = ({ progress, total, color, showPercentage }) => {
  const percentage = Math.round((progress / total) * 100);

  return (
    <div style={{ margin: "10px", padding: "10px" }}>
      <div
        style={{
          width: "100%",
          backgroundColor: "#e0e0e0",
          borderRadius: "4px",
          height: "20px",
          position: "relative",
        }}
      >
        <div
          style={{
            width: `${percentage}%`,
            backgroundColor: color,
            height: "100%",
            borderRadius: "4px",
            transition: "width 0.3s ease",
          }}
        />
        {showPercentage && (
          <div
            style={{
              position: "absolute",
              top: "50%",
              left: "50%",
              transform: "translate(-50%, -50%)",
              fontSize: "12px",
              fontWeight: "bold",
            }}
          >
            {percentage}%
          </div>
        )}
      </div>
      <p>
        Progress: {progress} / {total}
      </p>
    </div>
  );
};

// 9. Component with Nested Object Props
const Address = ({ address }) => {
  return (
    <div style={{ border: "1px solid #ccc", padding: "10px", margin: "10px" }}>
      <h4>Address:</h4>
      <p>{address.street}</p>
      <p>
        {address.city}, {address.state} {address.zip}
      </p>
      <p>Country: {address.country}</p>
    </div>
  );
};

// 10. Component with Mixed Props
const UserProfile = ({ user }) => {
  return (
    <div
      style={{
        border: "2px solid #007bff",
        padding: "20px",
        margin: "10px",
        borderRadius: "8px",
      }}
    >
      <h3>{user.name}</h3>
      <p>Age: {user.age}</p>
      <p>Email: {user.email}</p>
      <p>Joined: {new Date(user.joinDate).toLocaleDateString()}</p>

      <h4>Skills:</h4>
      <ul>
        {user.skills.map((skill, index) => (
          <li key={index}>{skill}</li>
        ))}
      </ul>

      <Address address={user.address} />

      <div>
        <h4>Preferences:</h4>
        <p>Theme: {user.preferences.theme}</p>
        <p>Language: {user.preferences.language}</p>
        <p>
          Notifications:{" "}
          {user.preferences.notifications ? "Enabled" : "Disabled"}
        </p>
      </div>
    </div>
  );
};

// Main demo component
const BasicPropsDemo = () => {
  // Sample data
  const sampleProduct = {
    name: "Laptop",
    price: 999,
    category: "Electronics",
    inStock: true,
    tags: ["computer", "portable", "work"],
  };

  const sampleTodos = [
    { text: "Learn React", completed: true },
    { text: "Build a project", completed: false },
    { text: "Deploy to production", completed: false },
  ];

  const sampleUser = {
    name: "John Doe",
    age: 30,
    email: "john@example.com",
    joinDate: "2023-01-15",
    skills: ["JavaScript", "React", "Node.js"],
    address: {
      street: "123 Main St",
      city: "New York",
      state: "NY",
      zip: "10001",
      country: "USA",
    },
    preferences: {
      theme: "dark",
      language: "English",
      notifications: true,
    },
  };

  return (
    <div style={{ padding: "20px", fontFamily: "Arial, sans-serif" }}>
      <h1>Basic Props Examples</h1>

      <section>
        <h2>1. Simple Props</h2>
        <Greeting name="Alice" age={25} />
        <Greeting name="Bob" age={30} />
      </section>

      <section>
        <h2>2. Destructured Props</h2>
        <UserCard
          name="Charlie"
          email="charlie@example.com"
          role="Developer"
          isActive={true}
        />
        <UserCard
          name="Diana"
          email="diana@example.com"
          role="Designer"
          isActive={false}
        />
      </section>

      <section>
        <h2>3. Class Component Props</h2>
        <ClassGreeting name="Eve" company="Tech Corp" />
      </section>

      <section>
        <h2>4. Object Props</h2>
        <ProductCard product={sampleProduct} />
      </section>

      <section>
        <h2>5. Conditional Rendering</h2>
        <StatusBanner
          type="success"
          message="Operation completed successfully!"
        />
        <StatusBanner type="error" message="Something went wrong!" />
        <StatusBanner type="warning" message="Please check your input!" />
        <StatusBanner type="info" message="For your information..." />
      </section>

      <section>
        <h2>6. Array Props</h2>
        <TodoList todos={sampleTodos} title="My Todo List" />
      </section>

      <section>
        <h2>7. Boolean Props</h2>
        <div style={{ display: "flex", gap: "10px", flexWrap: "wrap" }}>
          <Button
            label="Primary Large"
            isPrimary={true}
            isDisabled={false}
            size="large"
          />
          <Button
            label="Secondary Medium"
            isPrimary={false}
            isDisabled={false}
            size="medium"
          />
          <Button
            label="Disabled Small"
            isPrimary={true}
            isDisabled={true}
            size="small"
          />
        </div>
      </section>

      <section>
        <h2>8. Number Props</h2>
        <ProgressBar
          progress={75}
          total={100}
          color="#28a745"
          showPercentage={true}
        />
        <ProgressBar
          progress={30}
          total={50}
          color="#ffc107"
          showPercentage={false}
        />
      </section>

      <section>
        <h2>9. Complex Props</h2>
        <UserProfile user={sampleUser} />
      </section>
    </div>
  );
};

export default BasicPropsDemo;
export {
  Greeting,
  UserCard,
  ClassGreeting,
  ProductCard,
  StatusBanner,
  TodoList,
  Button,
  ProgressBar,
  Address,
  UserProfile,
};
