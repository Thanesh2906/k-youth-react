// Virtual DOM Example - Understanding React's Rendering Process

import React, { useState } from "react";

// Example demonstrating how React optimizes DOM updates
const VirtualDOMExample = () => {
  const [count, setCount] = useState(0);
  const [items, setItems] = useState(["Apple", "Banana", "Cherry"]);

  // Function to add new item
  const addItem = () => {
    const newItem = `Item ${items.length + 1}`;
    setItems([...items, newItem]);
  };

  // Function to remove item
  const removeItem = (index) => {
    const newItems = items.filter((_, i) => i !== index);
    setItems(newItems);
  };

  console.log("Component re-rendered!"); // This shows when React re-renders

  return (
    <div>
      <h2>Virtual DOM Example</h2>

      {/* Counter section - React only updates the changing parts */}
      <div
        style={{ border: "1px solid #ccc", padding: "10px", margin: "10px" }}
      >
        <h3>Counter: {count}</h3>
        <button onClick={() => setCount(count + 1)}>Increment</button>
        <button onClick={() => setCount(count - 1)}>Decrement</button>
        <p>
          React's Virtual DOM ensures only the counter text changes, not the
          entire component structure!
        </p>
      </div>

      {/* Dynamic list - React efficiently updates only changed items */}
      <div
        style={{ border: "1px solid #ccc", padding: "10px", margin: "10px" }}
      >
        <h3>Dynamic List</h3>
        <ul>
          {items.map((item, index) => (
            <li key={index}>
              {item}
              <button
                onClick={() => removeItem(index)}
                style={{ marginLeft: "10px" }}
              >
                Remove
              </button>
            </li>
          ))}
        </ul>
        <button onClick={addItem}>Add Item</button>
        <p>
          React's Virtual DOM efficiently updates only the parts of the list
          that change!
        </p>
      </div>

      {/* Static content - React knows this doesn't change */}
      <div
        style={{ border: "1px solid #ccc", padding: "10px", margin: "10px" }}
      >
        <h3>Static Content</h3>
        <p>
          This content never changes, so React's Virtual DOM ignores it during
          updates.
        </p>
        <p>This demonstrates React's efficiency in DOM manipulation.</p>
      </div>
    </div>
  );
};

// Comparison: Manual DOM vs React Virtual DOM
const ManualDOMExample = () => {
  // This is how you would manually update DOM (NOT recommended in React)
  const updateManually = () => {
    // Don't do this in React! This is just for educational purposes
    const element = document.getElementById("manual-counter");
    if (element) {
      const currentValue = parseInt(element.textContent) || 0;
      element.textContent = currentValue + 1;
    }
  };

  return (
    <div>
      <h2>Manual DOM Update (Educational Only)</h2>
      <p>
        Counter: <span id="manual-counter">0</span>
      </p>
      <button onClick={updateManually}>Update Manually (Not React Way)</button>
      <p style={{ color: "red" }}>
        ⚠️ Don't use manual DOM manipulation in React!
      </p>
    </div>
  );
};

export default VirtualDOMExample;
export { ManualDOMExample };
