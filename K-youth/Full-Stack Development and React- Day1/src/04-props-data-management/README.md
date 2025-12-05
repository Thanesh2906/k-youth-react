# Props Data Management

## What are Props?

Props (short for properties) are a way to pass data from parent components to child components in React. They are read-only and help create reusable components.

## Key Concepts

### 1. Passing Props

- Props are passed as attributes to JSX elements
- Similar to HTML attributes but can contain any JavaScript value
- Props flow down from parent to child (unidirectional data flow)

### 2. Receiving Props

- Functional components receive props as the first parameter
- Class components access props via `this.props`
- Props are always an object containing all passed properties

### 3. Types of Props

- **Primitive types**: strings, numbers, booleans
- **Objects**: complex data structures
- **Arrays**: lists of data
- **Functions**: event handlers and callbacks
- **React elements**: other components

### 4. Props Validation

- Use PropTypes to validate prop types
- Helps catch bugs during development
- Provides better documentation for components

### 5. Default Props

- Specify default values for props
- Used when props are not provided by parent
- Prevents undefined errors

## Best Practices

1. **Keep props immutable** - never modify props directly
2. **Use descriptive names** - make props self-documenting
3. **Validate props** - use PropTypes for type checking
4. **Provide defaults** - use defaultProps for optional props
5. **Keep components focused** - don't pass too many props

## Examples in this folder:

- `basic-props.js` - Basic prop passing and usage
- `prop-types.js` - Different types of props with examples
- `prop-validation.js` - PropTypes validation examples
- `default-props.js` - Default prop values
- `function-props.js` - Passing functions as props
- `children-props.js` - Using children prop
- `prop-drilling.js` - Prop drilling and solutions
- `destructuring-props.js` - Destructuring props patterns
