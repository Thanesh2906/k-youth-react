# React Hooks Teaching Project

This project is designed to teach students about React Hooks, specifically `useState` and `useEffect`, along with data fetching from APIs. It follows the concepts outlined in the React Hooks presentation.

## 🎯 Learning Objectives

Students will learn:

- How to use `useState` for state management in functional components
- How to use `useEffect` for side effects and lifecycle management
- How to fetch data from APIs using `fetch()`
- How to handle loading and error states
- How to display dynamic data in React components
- Best practices for React Hooks

## 📚 Project Structure

```
src/
├── components/
│   ├── Counter.js          # useState example with increment/decrement
│   ├── ToggleExample.js    # useState with boolean values
│   ├── Timer.js            # useEffect with cleanup function
│   ├── ItemList.js         # Data fetching with loading/error states
│   └── UserList.js         # Advanced example with toggle functionality
├── App.js                  # Main component showcasing all examples
└── index.js               # Entry point
```

## 🚀 Getting Started

### Prerequisites

- Node.js (v14 or higher)
- npm or yarn

### Installation

1. Clone or download this project
2. Navigate to the project directory:
   ```bash
   cd react-hooks-teaching-project
   ```
3. Install dependencies:
   ```bash
   npm install
   ```
4. Start the development server:
   ```bash
   npm start
   ```
5. Open http://localhost:3000 in your browser

## 📖 Components Overview

### 1. Counter Component (`useState` example)

- Demonstrates basic state management
- Shows increment, decrement, and reset functionality
- **Key concepts**: State variable, setState function, re-rendering

### 2. ToggleExample Component (`useState` with boolean)

- Shows/hides text based on boolean state
- **Key concepts**: Boolean state, conditional rendering

### 3. Timer Component (`useEffect` with cleanup)

- Implements a timer with start/stop/reset functionality
- **Key concepts**: useEffect, cleanup function, dependency array

### 4. ItemList Component (Data fetching)

- Fetches posts from JSONPlaceholder API
- **Key concepts**: API calls, loading states, error handling

### 5. UserList Component (Advanced example)

- Fetches users and toggles between showing all vs first 5
- **Key concepts**: Complex state management, data manipulation

## 🎨 Styling

The project uses **Tailwind CSS** for styling, loaded via CDN. This provides:

- Responsive design
- Modern UI components
- Easy-to-understand utility classes

## 📋 Teaching Activities

### Activity 1: useState Practice (15 minutes)

Have students modify the Counter component to:

- Add a step value (increment/decrement by 2, 5, 10)
- Add input validation (prevent negative numbers)
- Add a maximum limit

### Activity 2: useEffect Dependencies (15 minutes)

Ask students to:

- Modify the Timer component to log every 10 seconds
- Add a pause/resume feature
- Display the timer in different formats (HH:MM:SS)

### Activity 3: Data Fetching (20 minutes)

Challenge students to:

- Create a new component that fetches and displays photos
- Add search functionality to filter results
- Implement pagination

### Activity 4: Build Your Own Component (30 minutes)

Students should create a component that:

- Fetches data from a different API endpoint
- Manages multiple state variables
- Includes proper error handling
- Has an interactive feature (filter, sort, etc.)

## 🔧 Key Concepts Demonstrated

### useState Hook

```javascript
const [state, setState] = useState(initialValue);
```

- Adds state to functional components
- Returns current state and updater function
- Triggers re-renders when state changes

### useEffect Hook

```javascript
useEffect(() => {
  // Side effect code
  return () => {
    // Cleanup code
  };
}, [dependencies]);
```

- Handles side effects (API calls, timers, subscriptions)
- Dependency array controls when effect runs
- Cleanup function prevents memory leaks

### Data Fetching Pattern

```javascript
useEffect(() => {
  fetch(url)
    .then((response) => response.json())
    .then((data) => setData(data))
    .catch((error) => setError(error));
}, []);
```

- Fetch data on component mount
- Handle loading and error states
- Update state with fetched data

## 🛠️ Best Practices Demonstrated

1. **Always use keys** when rendering lists
2. **Handle loading states** for better UX
3. **Implement error handling** for API calls
4. **Use cleanup functions** in useEffect to prevent memory leaks
5. **Keep components small** and focused on single responsibilities
6. **Use descriptive state variable names**

## 🌐 API Endpoints Used

- **Posts**: https://jsonplaceholder.typicode.com/posts
- **Users**: https://jsonplaceholder.typicode.com/users

These are free, mock APIs perfect for learning and testing.

## 🎓 For Instructors

### Discussion Points

1. When would you use `useState` vs `useEffect`?
2. What happens if you forget the dependency array in `useEffect`?
3. How does React know when to re-render components?
4. What are the benefits of functional components over class components?

### Extension Ideas

1. Add a custom hook for data fetching
2. Implement useContext for global state
3. Add form handling with controlled components
4. Integrate with a real backend API

## 📝 Common Gotchas

1. **Missing dependency array**: Can cause infinite loops
2. **Stale closures**: Using outdated state values in useEffect
3. **Memory leaks**: Not cleaning up subscriptions/timers
4. **Missing keys**: Can cause rendering issues with lists

## 🤝 Contributing

Feel free to fork this project and add your own examples or improvements. This is meant to be a living educational resource!

## 📄 License

This project is open source and available under the MIT License.
