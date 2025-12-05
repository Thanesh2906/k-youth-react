// Main React Examples Index - Navigation for all topics
import React, { useState } from "react";
import ReactDOM from "react-dom/client";

// Import all demo components
import FunctionalComponentsDemo from "./02-react-components-development/functional-components";
import ClassComponentsDemo from "./02-react-components-development/class-components";
import JSXBasicsDemo from "./03-jsx-syntax-implementation/jsx-basics";
import JSXExpressionsDemo from "./03-jsx-syntax-implementation/jsx-expressions";
import BasicPropsDemo from "./04-props-data-management/basic-props";
import FunctionPropsDemo from "./04-props-data-management/function-props";

// Navigation component
const Navigation = ({ activeTab, onTabChange }) => {
  const tabs = [
    { id: "home", label: "Home", category: "main" },
    {
      id: "functional-components",
      label: "Functional Components",
      category: "Components",
    },
    {
      id: "class-components",
      label: "Class Components",
      category: "Components",
    },
    { id: "jsx-basics", label: "JSX Basics", category: "JSX" },
    { id: "jsx-expressions", label: "JSX Expressions", category: "JSX" },
    { id: "basic-props", label: "Basic Props", category: "Props" },
    { id: "function-props", label: "Function Props", category: "Props" },
  ];

  const categories = [...new Set(tabs.map((tab) => tab.category))];

  return (
    <nav
      style={{
        backgroundColor: "#f8f9fa",
        padding: "20px",
        borderBottom: "1px solid #dee2e6",
        position: "sticky",
        top: 0,
        zIndex: 100,
      }}
    >
      <h2 style={{ margin: "0 0 15px 0", color: "#007bff" }}>
        React Learning Examples
      </h2>
      <div style={{ display: "flex", flexWrap: "wrap", gap: "10px" }}>
        {categories.map((category) => (
          <div key={category} style={{ marginRight: "20px" }}>
            <strong style={{ color: "#6c757d", fontSize: "12px" }}>
              {category.toUpperCase()}
            </strong>
            <div style={{ display: "flex", gap: "5px", marginTop: "5px" }}>
              {tabs
                .filter((tab) => tab.category === category)
                .map((tab) => (
                  <button
                    key={tab.id}
                    onClick={() => onTabChange(tab.id)}
                    style={{
                      padding: "8px 16px",
                      border: "none",
                      borderRadius: "4px",
                      backgroundColor:
                        activeTab === tab.id ? "#007bff" : "#e9ecef",
                      color: activeTab === tab.id ? "white" : "#495057",
                      cursor: "pointer",
                      fontSize: "14px",
                      fontWeight: activeTab === tab.id ? "bold" : "normal",
                    }}
                  >
                    {tab.label}
                  </button>
                ))}
            </div>
          </div>
        ))}
      </div>
    </nav>
  );
};

// Home component with overview
const Home = () => {
  return (
    <div style={{ padding: "40px", textAlign: "center" }}>
      <h1 style={{ color: "#007bff", marginBottom: "30px" }}>
        Welcome to React Learning Examples
      </h1>

      <p style={{ fontSize: "18px", marginBottom: "40px", color: "#6c757d" }}>
        Comprehensive examples covering React fundamentals, components, JSX, and
        props
      </p>

      <div
        style={{
          display: "grid",
          gridTemplateColumns: "repeat(auto-fit, minmax(300px, 1fr))",
          gap: "30px",
          textAlign: "left",
        }}
      >
        <div
          style={{
            border: "1px solid #dee2e6",
            borderRadius: "8px",
            padding: "30px",
            backgroundColor: "#f8f9fa",
          }}
        >
          <h3 style={{ color: "#007bff", marginBottom: "15px" }}>
            🏗️ React Components Development
          </h3>
          <p style={{ marginBottom: "15px" }}>
            Learn how to create and use React components with both functional
            and class-based approaches.
          </p>
          <ul style={{ color: "#6c757d" }}>
            <li>Functional Components with Hooks</li>
            <li>Class Components with Lifecycle Methods</li>
            <li>State Management</li>
            <li>Event Handling</li>
            <li>Component Patterns</li>
          </ul>
        </div>

        <div
          style={{
            border: "1px solid #dee2e6",
            borderRadius: "8px",
            padding: "30px",
            backgroundColor: "#f8f9fa",
          }}
        >
          <h3 style={{ color: "#28a745", marginBottom: "15px" }}>
            🎯 JSX Syntax Implementation
          </h3>
          <p style={{ marginBottom: "15px" }}>
            Master JSX syntax and understand how to embed JavaScript expressions
            in your components.
          </p>
          <ul style={{ color: "#6c757d" }}>
            <li>JSX Basics and Rules</li>
            <li>JavaScript Expressions</li>
            <li>Conditional Rendering</li>
            <li>List Rendering</li>
            <li>Event Handlers</li>
          </ul>
        </div>

        <div
          style={{
            border: "1px solid #dee2e6",
            borderRadius: "8px",
            padding: "30px",
            backgroundColor: "#f8f9fa",
          }}
        >
          <h3 style={{ color: "#dc3545", marginBottom: "15px" }}>
            📊 Props Data Management
          </h3>
          <p style={{ marginBottom: "15px" }}>
            Understand how to pass data between components using props and
            create reusable components.
          </p>
          <ul style={{ color: "#6c757d" }}>
            <li>Basic Props Usage</li>
            <li>Function Props</li>
            <li>Prop Types and Validation</li>
            <li>Default Props</li>
            <li>Children Props</li>
          </ul>
        </div>
      </div>

      <div
        style={{
          marginTop: "40px",
          padding: "20px",
          backgroundColor: "#e7f3ff",
          borderRadius: "8px",
        }}
      >
        <h3 style={{ color: "#007bff", marginBottom: "15px" }}>
          Getting Started
        </h3>
        <p style={{ marginBottom: "10px" }}>
          Use the navigation above to explore different React concepts. Each
          section contains:
        </p>
        <ul style={{ textAlign: "left", display: "inline-block" }}>
          <li>Interactive examples you can see in action</li>
          <li>Well-commented code with explanations</li>
          <li>Best practices and common patterns</li>
          <li>Progressive difficulty from basic to advanced</li>
        </ul>
      </div>
    </div>
  );
};

// Main App component
const App = () => {
  const [activeTab, setActiveTab] = useState("home");

  const renderContent = () => {
    switch (activeTab) {
      case "home":
        return <Home />;
      case "functional-components":
        return <FunctionalComponentsDemo />;
      case "class-components":
        return <ClassComponentsDemo />;
      case "jsx-basics":
        return <JSXBasicsDemo />;
      case "jsx-expressions":
        return <JSXExpressionsDemo />;
      case "basic-props":
        return <BasicPropsDemo />;
      case "function-props":
        return <FunctionPropsDemo />;
      default:
        return <Home />;
    }
  };

  return (
    <div style={{ minHeight: "100vh", fontFamily: "Arial, sans-serif" }}>
      <Navigation activeTab={activeTab} onTabChange={setActiveTab} />
      <main>{renderContent()}</main>
      <footer
        style={{
          backgroundColor: "#f8f9fa",
          padding: "20px",
          textAlign: "center",
          borderTop: "1px solid #dee2e6",
          marginTop: "40px",
        }}
      >
        <p style={{ color: "#6c757d", margin: 0 }}>
          React Learning Examples - Full Stack Development Course
        </p>
      </footer>
    </div>
  );
};

// Render the app
const root = ReactDOM.createRoot(document.getElementById("root"));
root.render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
);

export default App;
