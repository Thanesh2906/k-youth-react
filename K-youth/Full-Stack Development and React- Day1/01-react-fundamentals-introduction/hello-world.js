// Basic React Component Example - Hello World

import React from "react";

// 1. Function Component (Modern React)
function HelloWorld() {
  return (
    <div>
      <h1>Hello, World!</h1>
      <p>This is my first React component!</p>
    </div>
  );
}

// 2. Class Component (Traditional React)
class HelloWorldClass extends React.Component {
  render() {
    return (
      <div>
        <h1>Hello from Class Component!</h1>
        <p>This is a class-based React component.</p>
      </div>
    );
  }
}

// 3. Arrow Function Component
const HelloWorldArrow = () => {
  return (
    <div>
      <h1>Hello from Arrow Function!</h1>
      <p>This is an arrow function React component.</p>
    </div>
  );
};
const HelloWorldArrow2 = () => {
  return (
    <div>
      <h1>Hello from Arrow Function!</h1>
      <p>This is an arrow function React component.</p>
    </div>
  );
};

// 4. Component with JavaScript Expression
const HelloWorldWithJS = () => {
  const name = "React Developer";
  const currentYear = new Date().getFullYear();

  return (
    <div>
      <h1>Hello, {name}!</h1>
      <p>Welcome to React in {currentYear}</p>
      <p>2 + 2 = {2 + 2}</p>
    </div>
  );
};

// Export components for use in other files
export default HelloWorld;
export { HelloWorldClass, HelloWorldArrow, HelloWorldWithJS };
