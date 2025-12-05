import React, { useState, useEffect } from "react";

function ItemList() {
  const [items, setItems] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    // Fetch data from JSONPlaceholder API as suggested in the presentation
    fetch("https://jsonplaceholder.typicode.com/posts")
      .then((response) => {
        if (!response.ok) {
          throw new Error("Network response was not ok");
        }
        return response.json();
      })
      .then((data) => {
        // Only take first 5 posts for better display
        setItems(data.slice(0, 5));
        setLoading(false);
      })
      .catch((error) => {
        setError(error.message);
        setLoading(false);
      });
  }, []); // Empty dependency array means this runs once on mount

  if (loading) {
    return (
      <div className="p-4 border rounded-lg bg-gray-50">
        <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-blue-500 mx-auto"></div>
        <p className="text-center mt-2 text-gray-600">Loading posts...</p>
      </div>
    );
  }

  if (error) {
    return (
      <div className="p-4 border rounded-lg bg-red-50">
        <p className="text-red-600">Error: {error}</p>
        <button
          onClick={() => window.location.reload()}
          className="mt-2 px-4 py-2 bg-red-500 text-white rounded hover:bg-red-600 transition-colors"
        >
          Retry
        </button>
      </div>
    );
  }

  return (
    <div className="p-4 border rounded-lg bg-gray-50">
      <h4 className="font-semibold mb-3">Recent Posts</h4>
      <ul className="space-y-2">
        {items.map((item) => (
          <li
            key={item.id}
            className="p-3 bg-white rounded-lg border border-gray-200"
          >
            <h5 className="font-medium text-sm text-gray-800 mb-1">
              {item.title}
            </h5>
            <p className="text-xs text-gray-600 line-clamp-2">{item.body}</p>
          </li>
        ))}
      </ul>
    </div>
  );
}

export default ItemList;
