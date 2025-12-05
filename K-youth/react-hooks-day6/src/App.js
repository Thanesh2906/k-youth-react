import React from "react";
import Counter from "./components/Counter";
import Timer from "./components/Timer";
import ItemList from "./components/ItemList";
import UserList from "./components/UserList";
import ToggleExample from "./components/ToggleExample";

function App() {
  return (
    <div className="min-h-screen bg-gray-100">
      <div className="container mx-auto px-4 py-8">
        <h1 className="text-4xl font-bold text-center text-blue-600 mb-8">
          React Hooks Teaching Project
        </h1>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
          {/* useState Examples */}
          <div className="bg-white rounded-lg shadow-md p-6">
            <h2 className="text-2xl font-semibold mb-4 text-green-600">
              useState Examples
            </h2>

            <div className="space-y-6">
              <div>
                <h3 className="text-lg font-medium mb-2">Counter Component</h3>
                <Counter />
              </div>

              <div>
                <h3 className="text-lg font-medium mb-2">Toggle Example</h3>
                <ToggleExample />
              </div>
            </div>
          </div>

          {/* useEffect Examples */}
          <div className="bg-white rounded-lg shadow-md p-6">
            <h2 className="text-2xl font-semibold mb-4 text-purple-600">
              useEffect Examples
            </h2>

            <div className="space-y-6">
              <div>
                <h3 className="text-lg font-medium mb-2">Timer Component</h3>
                <Timer />
              </div>
            </div>
          </div>

          {/* Data Fetching Examples */}
          <div className="bg-white rounded-lg shadow-md p-6">
            <h2 className="text-2xl font-semibold mb-4 text-red-600">
              Data Fetching with useEffect
            </h2>

            <div className="space-y-6">
              <div>
                <h3 className="text-lg font-medium mb-2">Posts List</h3>
                <ItemList />
              </div>
            </div>
          </div>

          {/* Advanced Example */}
          <div className="bg-white rounded-lg shadow-md p-6">
            <h2 className="text-2xl font-semibold mb-4 text-orange-600">
              Advanced Example
            </h2>

            <div className="space-y-6">
              <div>
                <h3 className="text-lg font-medium mb-2">
                  User List with Toggle
                </h3>
                <UserList />
              </div>
            </div>
          </div>
        </div>

        {/* Key Concepts */}
        <div className="mt-12 bg-white rounded-lg shadow-md p-6">
          <h2 className="text-2xl font-semibold mb-4 text-indigo-600">
            Key Concepts Demonstrated
          </h2>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <div className="p-4 bg-blue-50 rounded-lg">
              <h3 className="font-semibold text-blue-800">useState</h3>
              <p className="text-sm text-blue-600">
                State management in functional components
              </p>
            </div>
            <div className="p-4 bg-green-50 rounded-lg">
              <h3 className="font-semibold text-green-800">useEffect</h3>
              <p className="text-sm text-green-600">
                Side effects and lifecycle management
              </p>
            </div>
            <div className="p-4 bg-purple-50 rounded-lg">
              <h3 className="font-semibold text-purple-800">Data Fetching</h3>
              <p className="text-sm text-purple-600">
                Fetching data from APIs with error handling
              </p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default App;
