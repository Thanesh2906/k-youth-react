import React, { useState } from 'react';

function ToggleExample() {
  const [isVisible, setIsVisible] = useState(false);

  return (
    <div className="p-4 border rounded-lg bg-gray-50">
      <button 
        onClick={() => setIsVisible(!isVisible)}
        className="px-4 py-2 bg-green-500 text-white rounded hover:bg-green-600 transition-colors mb-3"
      >
        {isVisible ? 'Hide' : 'Show'} Text
      </button>
      
      {isVisible && (
        <div className="p-3 bg-blue-100 rounded-lg border-l-4 border-blue-500">
          <p className="text-blue-800">
            🎉 This text is now visible! This demonstrates how useState can manage boolean values 
            to control component visibility. Click the button above to hide this text.
          </p>
        </div>
      )}
    </div>
  );
}

export default ToggleExample; 