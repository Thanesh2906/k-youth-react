// Class Components Examples - Traditional React Approach

import React, { Component } from "react";

// 1. Simple Class Component
class SimpleClassComponent extends Component {
  render() {
    return (
      <div>
        <h3>Simple Class Component</h3>
        <p>This is a basic class component without state.</p>
      </div>
    );
  }
}

// 2. Class Component with State
class CounterClassComponent extends Component {
  constructor(props) {
    super(props);
    this.state = {
      count: 0,
      message: "Click the button!",
    };
  }

  increment = () => {
    this.setState((prevState) => ({
      count: prevState.count + 1,
      message: `Button clicked ${prevState.count + 1} times!`,
    }));
  };

  reset = () => {
    this.setState({
      count: 0,
      message: "Counter reset!",
    });
  };

  render() {
    const { count, message } = this.state;

    return (
      <div
        style={{ border: "1px solid #ccc", padding: "15px", margin: "10px" }}
      >
        <h3>Counter Class Component</h3>
        <p>Count: {count}</p>
        <p>{message}</p>
        <button onClick={this.increment}>Increment</button>
        <button onClick={this.reset}>Reset</button>
      </div>
    );
  }
}

// 3. Class Component with Lifecycle Methods
class LifecycleClassComponent extends Component {
  constructor(props) {
    super(props);
    this.state = {
      data: null,
      loading: true,
      error: null,
      updateCount: 0,
    };
    console.log("Constructor: Component created");
  }

  componentDidMount() {
    console.log("componentDidMount: Component mounted");
    this.fetchData();
  }

  componentDidUpdate(prevProps, prevState) {
    console.log("componentDidUpdate: Component updated");
    if (prevState.updateCount !== this.state.updateCount) {
      console.log(
        "Update count changed from",
        prevState.updateCount,
        "to",
        this.state.updateCount
      );
    }
  }

  componentWillUnmount() {
    console.log("componentWillUnmount: Component will be unmounted");
  }

  fetchData = async () => {
    try {
      this.setState({ loading: true, error: null });

      // Simulate API call
      await new Promise((resolve) => setTimeout(resolve, 1000));

      const mockData = {
        id: 1,
        name: "Class Component Data",
        description: "This is mock data from class component",
      };

      this.setState({ data: mockData, loading: false });
    } catch (error) {
      this.setState({ error: "Failed to fetch data", loading: false });
    }
  };

  updateCounter = () => {
    this.setState((prevState) => ({
      updateCount: prevState.updateCount + 1,
    }));
  };

  render() {
    const { data, loading, error, updateCount } = this.state;

    console.log("Render: Component rendering");

    if (loading) return <div>Loading...</div>;
    if (error) return <div style={{ color: "red" }}>Error: {error}</div>;

    return (
      <div
        style={{ border: "1px solid #ccc", padding: "15px", margin: "10px" }}
      >
        <h3>Lifecycle Class Component</h3>
        <p>ID: {data?.id}</p>
        <p>Name: {data?.name}</p>
        <p>Description: {data?.description}</p>
        <p>Update Count: {updateCount}</p>
        <button onClick={this.updateCounter}>Trigger Update</button>
        <button onClick={this.fetchData}>Refresh Data</button>
      </div>
    );
  }
}

// 4. Class Component with Form Handling
class FormClassComponent extends Component {
  constructor(props) {
    super(props);
    this.state = {
      formData: {
        name: "",
        email: "",
        message: "",
      },
      submitted: false,
    };
  }

  handleInputChange = (event) => {
    const { name, value } = event.target;
    this.setState((prevState) => ({
      formData: {
        ...prevState.formData,
        [name]: value,
      },
    }));
  };

  handleSubmit = (event) => {
    event.preventDefault();
    console.log("Form submitted:", this.state.formData);
    this.setState({ submitted: true });

    // Reset form after 2 seconds
    setTimeout(() => {
      this.setState({
        formData: { name: "", email: "", message: "" },
        submitted: false,
      });
    }, 2000);
  };

  render() {
    const { formData, submitted } = this.state;

    if (submitted) {
      return (
        <div
          style={{ border: "1px solid #ccc", padding: "15px", margin: "10px" }}
        >
          <h3>Form Class Component</h3>
          <p style={{ color: "green" }}>Form submitted successfully!</p>
        </div>
      );
    }

    return (
      <div
        style={{ border: "1px solid #ccc", padding: "15px", margin: "10px" }}
      >
        <h3>Form Class Component</h3>
        <form onSubmit={this.handleSubmit}>
          <div>
            <label>Name: </label>
            <input
              type="text"
              name="name"
              value={formData.name}
              onChange={this.handleInputChange}
              required
            />
          </div>
          <div>
            <label>Email: </label>
            <input
              type="email"
              name="email"
              value={formData.email}
              onChange={this.handleInputChange}
              required
            />
          </div>
          <div>
            <label>Message: </label>
            <textarea
              name="message"
              value={formData.message}
              onChange={this.handleInputChange}
              required
            />
          </div>
          <button type="submit">Submit</button>
        </form>
      </div>
    );
  }
}

// 5. Class Component with Error Boundary
class ErrorBoundaryComponent extends Component {
  constructor(props) {
    super(props);
    this.state = {
      hasError: false,
      error: null,
      errorInfo: null,
    };
  }

  static getDerivedStateFromError(error) {
    // Update state so the next render will show the fallback UI
    return { hasError: true };
  }

  componentDidCatch(error, errorInfo) {
    // Log error details
    console.log("Error caught by boundary:", error, errorInfo);
    this.setState({
      error,
      errorInfo,
    });
  }

  render() {
    if (this.state.hasError) {
      return (
        <div
          style={{ border: "2px solid red", padding: "15px", margin: "10px" }}
        >
          <h3>Something went wrong!</h3>
          <p style={{ color: "red" }}>
            Error: {this.state.error && this.state.error.toString()}
          </p>
          <details style={{ whiteSpace: "pre-wrap" }}>
            {this.state.error && this.state.error.stack}
            <br />
            {this.state.errorInfo.componentStack}
          </details>
        </div>
      );
    }

    return this.props.children;
  }
}

// Component that might throw an error
class BuggyComponent extends Component {
  constructor(props) {
    super(props);
    this.state = { throwError: false };
  }

  handleClick = () => {
    this.setState({ throwError: true });
  };

  render() {
    if (this.state.throwError) {
      throw new Error("This is a test error!");
    }

    return (
      <div
        style={{ border: "1px solid #ccc", padding: "15px", margin: "10px" }}
      >
        <h3>Buggy Component</h3>
        <p>This component can throw an error for testing Error Boundary.</p>
        <button onClick={this.handleClick}>Throw Error</button>
      </div>
    );
  }
}

// Main component that displays all examples
class ClassComponentsDemo extends Component {
  render() {
    return (
      <div>
        <h2>Class Components Examples</h2>
        <SimpleClassComponent />
        <CounterClassComponent />
        <LifecycleClassComponent />
        <FormClassComponent />

        <ErrorBoundaryComponent>
          <BuggyComponent />
        </ErrorBoundaryComponent>
      </div>
    );
  }
}

export default ClassComponentsDemo;
export {
  SimpleClassComponent,
  CounterClassComponent,
  LifecycleClassComponent,
  FormClassComponent,
  ErrorBoundaryComponent,
  BuggyComponent,
};
