import React from 'react';

export class ErrorBoundary extends React.Component<React.PropsWithChildren, { hasError: boolean }> {
  state = { hasError: false };
  static getDerivedStateFromError() {
    return { hasError: true };
  }
  render() {
    if (this.state.hasError) {
      return <div className="m-6 rounded-lg border border-red-200 bg-red-50 p-4 text-red-800">Something went wrong while rendering the dashboard.</div>;
    }
    return this.props.children;
  }
}
