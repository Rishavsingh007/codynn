import React, { useState } from 'react'
import PoweredBySection from '../PoweredBySection.jsx'

function App() {
  const [useNewVersion, setUseNewVersion] = useState(true)

  return (
    <div className="min-h-screen bg-gray-100">
      <div className="container mx-auto px-4 py-8">
        <h1 className="text-3xl font-bold text-center mb-8 text-gray-800">
          Powered By Section Demo
        </h1>
        
        <div className="mb-8 text-center">
          <button
            onClick={() => setUseNewVersion(!useNewVersion)}
            className="bg-blue-500 hover:bg-blue-700 text-white font-bold py-2 px-4 rounded mb-4"
          >
            Toggle Version: {useNewVersion ? 'New (SVG)' : 'Original (Image)'}
          </button>
        </div>

        <div className="bg-white rounded-lg shadow-lg p-6 mb-8">
          <h2 className="text-xl font-semibold mb-4 text-gray-700">
            {useNewVersion ? 'New Version with SVG Logo' : 'Original Version with Image'}
          </h2>
          <PoweredBySection useNewVersion={useNewVersion} />
        </div>

        <div className="bg-white rounded-lg shadow-lg p-6">
          <h2 className="text-xl font-semibold mb-4 text-gray-700">Comparison</h2>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div>
              <h3 className="text-lg font-medium mb-2 text-gray-600">Original Version</h3>
              <PoweredBySection useNewVersion={false} />
            </div>
            <div>
              <h3 className="text-lg font-medium mb-2 text-gray-600">New Version (SVG)</h3>
              <PoweredBySection useNewVersion={true} />
            </div>
          </div>
        </div>

        <div className="mt-8 bg-white rounded-lg shadow-lg p-6">
          <h2 className="text-xl font-semibold mb-4 text-gray-700">Key Differences</h2>
          <ul className="space-y-2 text-gray-600">
            <li>• <strong>New Version:</strong> Uses detailed SVG logo with multiple path elements</li>
            <li>• <strong>Original Version:</strong> Uses simple image tag with logo file</li>
            <li>• <strong>Styling:</strong> Both use the same container classes and layout structure</li>
            <li>• <strong>Responsive:</strong> Both maintain the same responsive behavior</li>
            <li>• <strong>Branding:</strong> Both include "Powered by" text and "ENGAGE" branding</li>
          </ul>
        </div>
      </div>
    </div>
  )
}

export default App