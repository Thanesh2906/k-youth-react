// JSX Basics - Understanding JSX Syntax and Rules

import React from "react";

// 1. Basic JSX Element
const BasicElement = () => {
  return <h1>Hello, JSX!</h1>;
};

// 2. JSX with Single Parent Element
const SingleParentElement = () => {
  return (
    <div >
      <h2 >Title</h2>
      <p>This is a paragraph.</p>
      <button>Click me</button>
    </div>
  );
};

// 3. JSX with React Fragment
const ReactFragmentExample = () => {
  return (
    <React.Fragment>
      <h2>Using React Fragment</h2>
      <p>No extra div wrapper needed!</p>
    </React.Fragment>
  );
};

// 4. JSX with Short Fragment Syntax
const ShortFragmentExample = () => {
  return (
    <>
      <h2>Short Fragment Syntax</h2>
      <p>Even cleaner than React.Fragment!</p>
    </>
  );
};

// 5. Self-Closing Tags
const SelfClosingTags = () => {
  return (
    <div>
      <h2>Self-Closing Tags</h2>
      <img src="https://via.placeholder.com/150" alt="Placeholder" />
      <br />
      <hr />
      <input type="text" placeholder="Enter text" />
    </div>
  );
};

// 6. Nested JSX Elements
const NestedElements = () => {
  return (
    <div>
      <header>
        <h1>Main Title</h1>
        <nav>
          <ul>
            <li>
              <a href="#home">Home</a>
            </li>
            <li>
              <a href="#about">About</a>
            </li>
            <li>
              <a href="#contact">Contact</a>
            </li>
          </ul>
        </nav>
      </header>
      <main>
        <article>
          <h2>Article Title</h2>
          <p>This is article content.</p>
        </article>
      </main>
      <footer>
        <p>&copy; 2024 JSX Examples</p>
      </footer>
    </div>
  );
};

// 7. JSX with Comments
const JSXWithComments = () => {
  return (
    <div>
      <h2>JSX with Comments</h2>
      {/* This is a JSX comment */}
      <p>Regular HTML comments don't work in JSX.</p>
      {/* 
        Multi-line JSX comment
        Use this syntax for comments
      */}
      <p>Use curly braces with /* */ for comments.</p>
    </div>
  );
};

// 8. JSX Attribute Naming (camelCase)
const JSXAttributes = () => {
  return (
    <div>
      <h2>JSX Attribute Naming</h2>
      {/* Use className instead of class */}
      <div className="container">
        <p>Using className instead of class</p>
      </div>

      {/* Use camelCase for attributes */}
      <label htmlFor="email">Email:</label>
      <input
        type="email"
        id="email"
        autoComplete="email"
        readOnly={false}
        tabIndex={1}
      />

      {/* Event handlers use camelCase */}
      <button onClick={() => alert("Clicked!")}>Click me</button>
    </div>
  );
};

// 9. JSX with Multiple Elements (Array)
const MultipleElements = () => {
  const elements = [
    <h3 key="title">Array of Elements</h3>,
    <p key="description">These elements are in an array.</p>,
    <button key="button">Array Button</button>,
  ];

  return (
    <div>
      <h2>Multiple Elements</h2>
      {elements}
    </div>
  );
};

// 10. JSX Gotchas and Common Mistakes
const JSXGotchas = () => {
  // Common mistakes (these are commented out because they would cause errors)

  // ❌ Multiple parent elements (won't work)
  // return (
  //   <h1>Title</h1>
  //   <p>Paragraph</p>
  // );

  // ❌ Unclosed tags (won't work)
  // return <div><p>Unclosed paragraph</div>;

  // ❌ Using class instead of className (won't work as expected)
  // return <div class="container">Content</div>;

  // ✅ Correct way
  return (
    <div>
      <h2>JSX Gotchas</h2>
      <div
        className="warning"
        style={{ backgroundColor: "#ffe6e6", padding: "10px" }}
      >
        <h3>Common JSX Mistakes to Avoid:</h3>
        <ul>
          <li>Multiple parent elements without wrapper</li>
          <li>Unclosed self-closing tags</li>
          <li>Using 'class' instead of 'className'</li>
          <li>Using 'for' instead of 'htmlFor'</li>
          <li>Forgetting to close tags</li>
        </ul>
      </div>
    </div>
  );
};

// Main component demonstrating all JSX basics
const JSXBasicsDemo = () => {
  return (
    <div style={{ padding: "20px", fontFamily: "Arial, sans-serif" }}>
      <h1>JSX Basics Examples</h1>

      <section style={{ marginBottom: "20px" }}>
        <BasicElement />
      </section>

      <section style={{ marginBottom: "20px" }}>
        <SingleParentElement />
      </section>

      <section style={{ marginBottom: "20px" }}>
        <ReactFragmentExample />
      </section>

      <section style={{ marginBottom: "20px" }}>
        <ShortFragmentExample />
      </section>

      <section style={{ marginBottom: "20px" }}>
        <SelfClosingTags />
      </section>

      <section style={{ marginBottom: "20px" }}>
        <NestedElements />
      </section>

      <section style={{ marginBottom: "20px" }}>
        <JSXWithComments />
      </section>

      <section style={{ marginBottom: "20px" }}>
        <JSXAttributes />
      </section>

      <section style={{ marginBottom: "20px" }}>
        <MultipleElements />
      </section>

      <section style={{ marginBottom: "20px" }}>
        <JSXGotchas />
      </section>
    </div>
  );
};

export default JSXBasicsDemo;
export {
  BasicElement,
  SingleParentElement,
  ReactFragmentExample,
  ShortFragmentExample,
  SelfClosingTags,
  NestedElements,
  JSXWithComments,
  JSXAttributes,
  MultipleElements,
  JSXGotchas,
};
