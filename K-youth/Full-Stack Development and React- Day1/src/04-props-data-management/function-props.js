// Function Props Examples - Passing Functions as Props

import React, { useState } from "react";

// 1. Basic Button with onClick Function Prop
const ClickableButton = ({ label, onClick, disabled }) => {
  return (
    <button
      onClick={onClick}
      disabled={disabled}
      style={{
        padding: "10px 20px",
        margin: "5px",
        backgroundColor: disabled ? "#ccc" : "#007bff",
        color: "white",
        border: "none",
        borderRadius: "4px",
        cursor: disabled ? "not-allowed" : "pointer",
      }}
    >
      {label}
    </button>
  );
};

// 2. Input Component with onChange Function Prop
const CustomInput = ({
  label,
  value,
  onChange,
  type = "text",
  placeholder,
}) => {
  return (
    <div style={{ margin: "10px 0" }}>
      <label style={{ display: "block", marginBottom: "5px" }}>{label}</label>
      <input
        type={type}
        value={value}
        onChange={onChange}
        placeholder={placeholder}
        style={{
          padding: "8px",
          border: "1px solid #ccc",
          borderRadius: "4px",
          width: "200px",
        }}
      />
    </div>
  );
};

// 3. List Item with Multiple Function Props
const ListItem = ({ item, onEdit, onDelete, onToggle }) => {
  return (
    <div
      style={{
        display: "flex",
        alignItems: "center",
        padding: "10px",
        border: "1px solid #eee",
        margin: "5px 0",
        borderRadius: "4px",
      }}
    >
      <input
        type="checkbox"
        checked={item.completed}
        onChange={() => onToggle(item.id)}
        style={{ marginRight: "10px" }}
      />
      <span
        style={{
          flex: 1,
          textDecoration: item.completed ? "line-through" : "none",
          color: item.completed ? "#888" : "#000",
        }}
      >
        {item.text}
      </span>
      <button
        onClick={() => onEdit(item.id)}
        style={{
          marginLeft: "10px",
          padding: "5px 10px",
          backgroundColor: "#28a745",
          color: "white",
          border: "none",
          borderRadius: "3px",
        }}
      >
        Edit
      </button>
      <button
        onClick={() => onDelete(item.id)}
        style={{
          marginLeft: "5px",
          padding: "5px 10px",
          backgroundColor: "#dc3545",
          color: "white",
          border: "none",
          borderRadius: "3px",
        }}
      >
        Delete
      </button>
    </div>
  );
};

// 4. Modal Component with Function Props
const Modal = ({ isOpen, onClose, title, children }) => {
  if (!isOpen) return null;

  return (
    <div
      style={{
        position: "fixed",
        top: 0,
        left: 0,
        right: 0,
        bottom: 0,
        backgroundColor: "rgba(0, 0, 0, 0.5)",
        display: "flex",
        justifyContent: "center",
        alignItems: "center",
        zIndex: 1000,
      }}
    >
      <div
        style={{
          backgroundColor: "white",
          padding: "20px",
          borderRadius: "8px",
          minWidth: "300px",
          maxWidth: "500px",
        }}
      >
        <div
          style={{
            display: "flex",
            justifyContent: "space-between",
            alignItems: "center",
            marginBottom: "15px",
          }}
        >
          <h3>{title}</h3>
          <button
            onClick={onClose}
            style={{
              background: "none",
              border: "none",
              fontSize: "20px",
              cursor: "pointer",
            }}
          >
            ×
          </button>
        </div>
        {children}
      </div>
    </div>
  );
};

// 5. Form Component with Validation Function Props
const ContactForm = ({ onSubmit, onValidate }) => {
  const [formData, setFormData] = useState({
    name: "",
    email: "",
    message: "",
  });
  const [errors, setErrors] = useState({});

  const handleChange = (field, value) => {
    setFormData((prev) => ({
      ...prev,
      [field]: value,
    }));

    // Clear error when user starts typing
    if (errors[field]) {
      setErrors((prev) => ({
        ...prev,
        [field]: "",
      }));
    }
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    const validationErrors = onValidate(formData);

    if (Object.keys(validationErrors).length === 0) {
      onSubmit(formData);
      setFormData({ name: "", email: "", message: "" });
    } else {
      setErrors(validationErrors);
    }
  };

  return (
    <form
      onSubmit={handleSubmit}
      style={{ border: "1px solid #ccc", padding: "20px", borderRadius: "8px" }}
    >
      <h3>Contact Form</h3>

      <div style={{ marginBottom: "15px" }}>
        <label style={{ display: "block", marginBottom: "5px" }}>Name:</label>
        <input
          type="text"
          value={formData.name}
          onChange={(e) => handleChange("name", e.target.value)}
          style={{
            width: "100%",
            padding: "8px",
            border: errors.name ? "1px solid red" : "1px solid #ccc",
            borderRadius: "4px",
          }}
        />
        {errors.name && (
          <span style={{ color: "red", fontSize: "12px" }}>{errors.name}</span>
        )}
      </div>

      <div style={{ marginBottom: "15px" }}>
        <label style={{ display: "block", marginBottom: "5px" }}>Email:</label>
        <input
          type="email"
          value={formData.email}
          onChange={(e) => handleChange("email", e.target.value)}
          style={{
            width: "100%",
            padding: "8px",
            border: errors.email ? "1px solid red" : "1px solid #ccc",
            borderRadius: "4px",
          }}
        />
        {errors.email && (
          <span style={{ color: "red", fontSize: "12px" }}>{errors.email}</span>
        )}
      </div>

      <div style={{ marginBottom: "15px" }}>
        <label style={{ display: "block", marginBottom: "5px" }}>
          Message:
        </label>
        <textarea
          value={formData.message}
          onChange={(e) => handleChange("message", e.target.value)}
          rows="4"
          style={{
            width: "100%",
            padding: "8px",
            border: errors.message ? "1px solid red" : "1px solid #ccc",
            borderRadius: "4px",
          }}
        />
        {errors.message && (
          <span style={{ color: "red", fontSize: "12px" }}>
            {errors.message}
          </span>
        )}
      </div>

      <button
        type="submit"
        style={{
          padding: "10px 20px",
          backgroundColor: "#007bff",
          color: "white",
          border: "none",
          borderRadius: "4px",
          cursor: "pointer",
        }}
      >
        Submit
      </button>
    </form>
  );
};

// 6. Card Component with Multiple Action Props
const ActionCard = ({
  title,
  description,
  onPrimaryAction,
  onSecondaryAction,
  primaryLabel,
  secondaryLabel,
}) => {
  return (
    <div
      style={{
        border: "1px solid #ddd",
        borderRadius: "8px",
        padding: "20px",
        margin: "10px",
        boxShadow: "0 2px 4px rgba(0,0,0,0.1)",
      }}
    >
      <h4>{title}</h4>
      <p>{description}</p>
      <div style={{ display: "flex", gap: "10px", marginTop: "15px" }}>
        <button
          onClick={onPrimaryAction}
          style={{
            padding: "8px 16px",
            backgroundColor: "#007bff",
            color: "white",
            border: "none",
            borderRadius: "4px",
            cursor: "pointer",
          }}
        >
          {primaryLabel}
        </button>
        <button
          onClick={onSecondaryAction}
          style={{
            padding: "8px 16px",
            backgroundColor: "#6c757d",
            color: "white",
            border: "none",
            borderRadius: "4px",
            cursor: "pointer",
          }}
        >
          {secondaryLabel}
        </button>
      </div>
    </div>
  );
};

// Main demo component
const FunctionPropsDemo = () => {
  const [count, setCount] = useState(0);
  const [inputValue, setInputValue] = useState("");
  const [isModalOpen, setIsModalOpen] = useState(false);
  const [todos, setTodos] = useState([
    { id: 1, text: "Learn React", completed: false },
    { id: 2, text: "Build a project", completed: true },
    { id: 3, text: "Deploy to production", completed: false },
  ]);

  // Event handlers
  const handleIncrement = () => setCount(count + 1);
  const handleDecrement = () => setCount(count - 1);
  const handleReset = () => setCount(0);

  const handleInputChange = (e) => setInputValue(e.target.value);

  const handleTodoToggle = (id) => {
    setTodos(
      todos.map((todo) =>
        todo.id === id ? { ...todo, completed: !todo.completed } : todo
      )
    );
  };

  const handleTodoEdit = (id) => {
    alert(`Edit todo with ID: ${id}`);
  };

  const handleTodoDelete = (id) => {
    setTodos(todos.filter((todo) => todo.id !== id));
  };

  const handleFormSubmit = (formData) => {
    console.log("Form submitted:", formData);
    alert("Form submitted successfully!");
  };

  const handleFormValidate = (formData) => {
    const errors = {};

    if (!formData.name.trim()) {
      errors.name = "Name is required";
    }

    if (!formData.email.trim()) {
      errors.email = "Email is required";
    } else if (!/\S+@\S+\.\S+/.test(formData.email)) {
      errors.email = "Email is invalid";
    }

    if (!formData.message.trim()) {
      errors.message = "Message is required";
    }

    return errors;
  };

  return (
    <div style={{ padding: "20px", fontFamily: "Arial, sans-serif" }}>
      <h1>Function Props Examples</h1>

      <section style={{ marginBottom: "30px" }}>
        <h2>1. Basic Function Props</h2>
        <p>Counter: {count}</p>
        <ClickableButton label="Increment" onClick={handleIncrement} />
        <ClickableButton label="Decrement" onClick={handleDecrement} />
        <ClickableButton label="Reset" onClick={handleReset} />
      </section>

      <section style={{ marginBottom: "30px" }}>
        <h2>2. Input with onChange</h2>
        <CustomInput
          label="Enter some text:"
          value={inputValue}
          onChange={handleInputChange}
          placeholder="Type here..."
        />
        <p>You typed: {inputValue}</p>
      </section>

      <section style={{ marginBottom: "30px" }}>
        <h2>3. List with Multiple Actions</h2>
        <div>
          {todos.map((todo) => (
            <ListItem
              key={todo.id}
              item={todo}
              onEdit={handleTodoEdit}
              onDelete={handleTodoDelete}
              onToggle={handleTodoToggle}
            />
          ))}
        </div>
      </section>

      <section style={{ marginBottom: "30px" }}>
        <h2>4. Modal with Function Props</h2>
        <button
          onClick={() => setIsModalOpen(true)}
          style={{
            padding: "10px 20px",
            backgroundColor: "#007bff",
            color: "white",
            border: "none",
            borderRadius: "4px",
          }}
        >
          Open Modal
        </button>
        <Modal
          isOpen={isModalOpen}
          onClose={() => setIsModalOpen(false)}
          title="Example Modal"
        >
          <p>This is a modal with function props!</p>
          <button
            onClick={() => setIsModalOpen(false)}
            style={{
              padding: "8px 16px",
              backgroundColor: "#28a745",
              color: "white",
              border: "none",
              borderRadius: "4px",
            }}
          >
            Close
          </button>
        </Modal>
      </section>

      <section style={{ marginBottom: "30px" }}>
        <h2>5. Form with Validation</h2>
        <ContactForm
          onSubmit={handleFormSubmit}
          onValidate={handleFormValidate}
        />
      </section>

      <section style={{ marginBottom: "30px" }}>
        <h2>6. Action Cards</h2>
        <ActionCard
          title="Sample Card"
          description="This card demonstrates multiple action props."
          primaryLabel="Primary Action"
          secondaryLabel="Secondary Action"
          onPrimaryAction={() => alert("Primary action clicked!")}
          onSecondaryAction={() => alert("Secondary action clicked!")}
        />
      </section>
    </div>
  );
};

export default FunctionPropsDemo;
export {
  ClickableButton,
  CustomInput,
  ListItem,
  Modal,
  ContactForm,
  ActionCard,
};
