# React Components Development

## Overview

Components are the building blocks of React applications. They let you split the UI into independent, reusable pieces, and think about each piece in isolation.

## Types of Components

### 1. Functional Components

- Modern approach using functions
- Use hooks for state and lifecycle
- More concise and easier to test
- Recommended for new React applications

### 2. Class Components

- Traditional approach using ES6 classes
- Have built-in lifecycle methods
- Still supported but less common in modern React

## Component Lifecycle

### Functional Components (with Hooks)

- `useEffect` for side effects
- `useState` for state management
- `useContext` for context consumption
- Custom hooks for reusable logic

### Class Components

- `componentDidMount` - runs after component mounts
- `componentDidUpdate` - runs after component updates
- `componentWillUnmount` - runs before component unmounts
- `render` - returns JSX to be rendered

## Component Patterns

1. **Container vs Presentational Components**
2. **Higher-Order Components (HOCs)**
3. **Render Props**
4. **Compound Components**
5. **Controlled vs Uncontrolled Components**

## Examples in this folder:

- `functional-components.js` - Modern functional components with hooks
- `class-components.js` - Traditional class components
- `lifecycle-examples.js` - Component lifecycle demonstrations
- `component-patterns.js` - Common React patterns
- `custom-hooks.js` - Creating and using custom hooks
- `component-communication.js` - Parent-child component communication
