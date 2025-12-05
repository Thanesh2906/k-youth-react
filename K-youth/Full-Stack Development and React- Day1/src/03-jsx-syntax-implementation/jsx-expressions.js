// JSX Expressions - Embedding JavaScript in JSX

import React from "react";

// 1. Basic Variable Expressions
const VariableExpressions = () => {
  const name = "React Developer";
  const age = 25;
  const isActive = true;

  return (
    <div>
      <h2>Variable Expressions</h2>
      <p>Name: {name}</p>
      <p>Age: {age}</p>
      <p>Status: {isActive ? "Active" : "Inactive"}</p>
    </div>
  );
};

// 2. Mathematical Expressions
const MathExpressions = () => {
  const num1 = 10;
  const num2 = 5;

  return (
    <div>
      <h2>Mathematical Expressions</h2>
      <p>
        {num1} + {num2} = {num1 + num2}
      </p>
      <p>
        {num1} - {num2} = {num1 - num2}
      </p>
      <p>
        {num1} * {num2} = {num1 * num2}
      </p>
      <p>
        {num1} / {num2} = {num1 / num2}
      </p>
      <p>
        {num1} % {num2} = {num1 % num2}
      </p>
      <p>
        Square of {num1} = {Math.pow(num1, 2)}
      </p>
    </div>
  );
};

// 3. String Expressions
const StringExpressions = () => {
  const firstName = "John";
  const lastName = "Doe";
  const message = "Welcome to React!";

  return (
    <div>
      <h2>String Expressions</h2>
      <p>Full Name: {firstName + " " + lastName}</p>
      <p>Full Name (Template): {`${firstName} ${lastName}`}</p>
      <p>Message Length: {message.length}</p>
      <p>Uppercase: {message.toUpperCase()}</p>
      <p>First Character: {message.charAt(0)}</p>
      <p>Reversed: {message.split("").reverse().join("")}</p>
    </div>
  );
};

// 4. Date and Time Expressions
const DateTimeExpressions = () => {
  const now = new Date();

  return (
    <div>
      <h2>Date and Time Expressions</h2>
      <p>Current Date: {now.toDateString()}</p>
      <p>Current Time: {now.toTimeString()}</p>
      <p>Year: {now.getFullYear()}</p>
      <p>Month: {now.getMonth() + 1}</p>
      <p>Day: {now.getDate()}</p>
      <p>ISO String: {now.toISOString()}</p>
    </div>
  );
};

// 5. Object Expressions
const ObjectExpressions = () => {
  const user = {
    name: "Alice",
    email: "alice@example.com",
    age: 30,
    hobbies: ["reading", "swimming", "coding"],
  };

  const address = {
    street: "123 Main St",
    city: "New York",
    zip: "10001",
  };

  return (
    <div>
      <h2>Object Expressions</h2>
      <p>User Name: {user.name}</p>
      <p>Email: {user.email}</p>
      <p>Age: {user.age}</p>
      <p>First Hobby: {user.hobbies[0]}</p>
      <p>Number of Hobbies: {user.hobbies.length}</p>
      <p>
        Address: {address.street}, {address.city} {address.zip}
      </p>
      <p>Full Address: {`${address.street}, ${address.city} ${address.zip}`}</p>
    </div>
  );
};

// 6. Array Expressions
const ArrayExpressions = () => {
  const numbers = [1, 2, 3, 4, 5];
  const colors = ["red", "green", "blue"];
  const mixed = [1, "hello", true, null, undefined];

  return (
    <div>
      <h2>Array Expressions</h2>
      <p>Numbers: {numbers.join(", ")}</p>
      <p>Colors: {colors.join(" | ")}</p>
      <p>First Number: {numbers[0]}</p>
      <p>Last Color: {colors[colors.length - 1]}</p>
      <p>Array Length: {numbers.length}</p>
      <p>Sum: {numbers.reduce((a, b) => a + b, 0)}</p>
      <p>
        Mixed Array:{" "}
        {mixed.filter((item) => item !== null && item !== undefined).join(", ")}
      </p>
    </div>
  );
};

// 7. Function Call Expressions
const FunctionCallExpressions = () => {
  const greet = (name) => `Hello, ${name}!`;
  const getRandomNumber = () => Math.floor(Math.random() * 100);
  const isEven = (num) => num % 2 === 0;

  const randomNum = getRandomNumber();

  return (
    <div>
      <h2>Function Call Expressions</h2>
      <p>Greeting: {greet("React")}</p>
      <p>Random Number: {randomNum}</p>
      <p>
        Is {randomNum} even? {isEven(randomNum) ? "Yes" : "No"}
      </p>
      <p>Current timestamp: {Date.now()}</p>
      <p>Random decimal: {Math.random().toFixed(3)}</p>
    </div>
  );
};

// 8. Conditional Expressions (Ternary)
const ConditionalExpressions = () => {
  const isLoggedIn = true;
  const user = { name: "John", role: "admin" };
  const score = 85;
  const temperature = 25;

  return (
    <div>
      <h2>Conditional Expressions</h2>
      <p>Status: {isLoggedIn ? "Logged In" : "Logged Out"}</p>
      <p>
        Access Level: {user.role === "admin" ? "Full Access" : "Limited Access"}
      </p>
      <p>
        Grade: {score >= 90 ? "A" : score >= 80 ? "B" : score >= 70 ? "C" : "F"}
      </p>
      <p>
        Weather: {temperature > 30 ? "Hot" : temperature > 20 ? "Warm" : "Cold"}
      </p>
      <p>Welcome {isLoggedIn ? user.name : "Guest"}</p>
    </div>
  );
};

// 9. Logical Expressions
const LogicalExpressions = () => {
  const user = { name: "Jane", premium: true };
  const notifications = ["Message 1", "Message 2"];
  const errors = [];

  return (
    <div>
      <h2>Logical Expressions</h2>
      <p>Premium User: {user.premium && "✅ Premium Features Available"}</p>
      <p>
        Notifications:{" "}
        {notifications.length > 0 && `${notifications.length} new messages`}
      </p>
      <p>Errors: {errors.length > 0 && "⚠️ There are errors to fix"}</p>
      <p>Default Value: {user.displayName || user.name || "Anonymous"}</p>
      <p>Fallback: {null || undefined || 0 || "" || "Default Value"}</p>
    </div>
  );
};

// 10. Complex Expressions
const ComplexExpressions = () => {
  const products = [
    { name: "Laptop", price: 999, category: "Electronics" },
    { name: "Book", price: 29, category: "Education" },
    { name: "Headphones", price: 199, category: "Electronics" },
  ];

  const user = { budget: 500, preferences: ["Electronics"] };

  return (
    <div>
      <h2>Complex Expressions</h2>
      <p>Total Products: {products.length}</p>
      <p>
        Average Price: $
        {(
          products.reduce((sum, p) => sum + p.price, 0) / products.length
        ).toFixed(2)}
      </p>
      <p>
        Electronics Count:{" "}
        {products.filter((p) => p.category === "Electronics").length}
      </p>
      <p>
        Affordable Products:{" "}
        {products.filter((p) => p.price <= user.budget).length}
      </p>
      <p>
        Recommended:{" "}
        {products
          .filter(
            (p) =>
              p.price <= user.budget && user.preferences.includes(p.category)
          )
          .map((p) => p.name)
          .join(", ") || "None"}
      </p>
    </div>
  );
};

// Main component demonstrating all expression types
const JSXExpressionsDemo = () => {
  return (
    <div style={{ padding: "20px", fontFamily: "Arial, sans-serif" }}>
      <h1>JSX Expressions Examples</h1>

      <div style={{ display: "grid", gap: "20px" }}>
        <VariableExpressions />
        <MathExpressions />
        <StringExpressions />
        <DateTimeExpressions />
        <ObjectExpressions />
        <ArrayExpressions />
        <FunctionCallExpressions />
        <ConditionalExpressions />
        <LogicalExpressions />
        <ComplexExpressions />
      </div>
    </div>
  );
};

export default JSXExpressionsDemo;
export {
  VariableExpressions,
  MathExpressions,
  StringExpressions,
  DateTimeExpressions,
  ObjectExpressions,
  ArrayExpressions,
  FunctionCallExpressions,
  ConditionalExpressions,
  LogicalExpressions,
  ComplexExpressions,
};
