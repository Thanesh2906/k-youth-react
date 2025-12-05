// Main App component demonstrating React fundamentals
import React from "react";
import HelloWorld, {
  HelloWorldClass,
  HelloWorldArrow,
  HelloWorldWithJS,
} from "./hello-world";
import VirtualDOMExample from "./virtual-dom-example";

function App() {
  return (
    <div style={{ padding: "20px", fontFamily: "Arial, sans-serif" }}>
      <header style={{ textAlign: "center", marginBottom: "30px" }}>
        <h1>React Fundamentals Introduction</h1>
        <p>Understanding the basics of React development</p>
      </header>

      <main>
        <section style={{ marginBottom: "40px" }}>
          <h2>Different Ways to Create Components</h2>
          <div style={{ display: "grid", gap: "20px" }}>
            <HelloWorld />
            <HelloWorldClass />
            <HelloWorldArrow />
            <HelloWorldWithJS />
          </div>
        </section>

        <section>
          <h2>Virtual DOM in Action</h2>
          <VirtualDOMExample />
        </section>
      </main>

      <footer
        style={{
          textAlign: "center",
          marginTop: "40px",
          padding: "20px",
          backgroundColor: "#f5f5f5",
        }}
      >
        <p>React Fundamentals - Building blocks of modern web development</p>
      </footer>
    </div>
  );
}

export default App;
