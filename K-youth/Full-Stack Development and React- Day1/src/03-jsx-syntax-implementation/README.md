# JSX Syntax Implementation

## What is JSX?

JSX (JavaScript XML) is a syntax extension for JavaScript that lets you write HTML-like markup inside a JavaScript file. It's a powerful feature that makes React components more readable and easier to write.

## Key Concepts

### 1. JSX Elements

- JSX elements look like HTML but are actually JavaScript expressions
- They must be wrapped in a single parent element or React Fragment
- Self-closing tags must include the closing slash

### 2. JavaScript Expressions in JSX

- Use curly braces `{}` to embed JavaScript expressions
- Can include variables, function calls, and complex expressions
- Cannot include statements (if, for, while)

### 3. JSX Attributes

- Use camelCase for attribute names (className instead of class)
- Style attribute accepts an object, not a string
- Event handlers use camelCase (onClick instead of onclick)

### 4. Conditional Rendering

- Use ternary operators `condition ? true : false`
- Use logical AND `condition && element`
- Use if statements outside JSX return

### 5. Lists and Keys

- Use `map()` to render lists of elements
- Each list item needs a unique `key` prop
- Keys help React identify which items have changed

## JSX Rules

1. **Single Parent Element**: JSX expressions must have one parent element
2. **Self-Closing Tags**: All tags must be closed
3. **camelCase Attributes**: Use camelCase for DOM attributes
4. **className**: Use `className` instead of `class`
5. **Expressions Only**: Only expressions allowed in `{}`, not statements

## Examples in this folder:

- `jsx-basics.js` - Basic JSX syntax and rules
- `jsx-expressions.js` - Embedding JavaScript expressions
- `conditional-rendering.js` - Different ways to conditionally render
- `lists-and-keys.js` - Rendering lists with proper keys
- `jsx-attributes.js` - Working with attributes and props
- `jsx-styling.js` - Styling components with JSX
