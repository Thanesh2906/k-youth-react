import React, { useState, useEffect } from "react";

function UserList() {
  const [users, setUsers] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [showAll, setShowAll] = useState(false);

  useEffect(() => {
    // Fetch users from JSONPlaceholder API as suggested in the presentation
    fetch("https://jsonplaceholder.typicode.com/users")
      .then((response) => {
        if (!response.ok) {
          throw new Error("Failed to fetch users");
        }
        return response.json();
      })
      .then((data) => {
        setUsers(data);
        setLoading(false);
      })
      .catch((error) => {
        setError(error.message);
        setLoading(false);
      });
  }, []);

  if (loading) {
    return (
      <div className="p-4 border rounded-lg bg-gray-50">
        <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-orange-500 mx-auto"></div>
        <p className="text-center mt-2 text-gray-600">Loading users...</p>
      </div>
    );
  }

  if (error) {
    return (
      <div className="p-4 border rounded-lg bg-red-50">
        <p className="text-red-600">Error: {error}</p>
      </div>
    );
  }

  const displayedUsers = showAll ? users : users.slice(0, 5);

  return (
    <div className="p-4 border rounded-lg bg-gray-50">
      <div className="flex justify-between items-center mb-4">
        <h4 className="font-semibold">Users</h4>
        <button
          onClick={() => setShowAll(!showAll)}
          className="px-4 py-2 bg-orange-500 text-white rounded hover:bg-orange-600 transition-colors"
        >
          {showAll ? "Show First 5" : "Show All"}
        </button>
      </div>

      <div className="space-y-2">
        {displayedUsers.map((user) => (
          <div
            key={user.id}
            className="p-3 bg-white rounded-lg border border-gray-200"
          >
            <div className="flex justify-between items-start">
              <div>
                <h5 className="font-medium text-gray-800">{user.name}</h5>
                <p className="text-sm text-gray-600">{user.email}</p>
                <p className="text-xs text-gray-500">{user.phone}</p>
              </div>
              <div className="text-right">
                <p className="text-xs text-gray-500">{user.company.name}</p>
                <p className="text-xs text-gray-400">{user.address.city}</p>
              </div>
            </div>
          </div>
        ))}
      </div>

      <p className="text-sm text-gray-600 mt-3 text-center">
        Showing {displayedUsers.length} of {users.length} users
      </p>
    </div>
  );
}

export default UserList;
