import Navbar from '../../components/Navbar';

export default function Pricing() {
  return (
    <div className="min-h-screen bg-gray-50">
      <Navbar />
      <div className="max-w-7xl mx-auto py-12 px-4 sm:px-6 lg:px-8">
        <div className="text-center">
          <h1 className="text-4xl font-bold text-gray-900">Pricing</h1>
          <p className="mt-4 text-lg text-gray-600">
            Choose the plan that fits your needs.
          </p>
        </div>
        <div className="mt-12 grid gap-8 lg:grid-cols-3 lg:gap-x-8">
          <div className="bg-white rounded-lg shadow-md p-6">
            <h2 className="text-2xl font-bold text-gray-900">Free</h2>
            <p className="mt-4 text-gray-600">Get started with basic features.</p>
            <p className="mt-8">
              <span className="text-4xl font-bold">$0</span>
              <span className="text-gray-600">/month</span>
            </p>
            <ul className="mt-8 space-y-4">
              <li>10 captions per month</li>
              <li>Basic AI model</li>
            </ul>
          </div>
          <div className="bg-white rounded-lg shadow-md p-6 border-2 border-blue-500">
            <h2 className="text-2xl font-bold text-gray-900">Pro</h2>
            <p className="mt-4 text-gray-600">For creators and small businesses.</p>
            <p className="mt-8">
              <span className="text-4xl font-bold">$9.99</span>
              <span className="text-gray-600">/month</span>
            </p>
            <ul className="mt-8 space-y-4">
              <li>Unlimited captions</li>
              <li>Advanced AI model</li>
              <li>Priority support</li>
            </ul>
          </div>
          <div className="bg-white rounded-lg shadow-md p-6">
            <h2 className="text-2xl font-bold text-gray-900">Enterprise</h2>
            <p className="mt-4 text-gray-600">For large teams and organizations.</p>
            <p className="mt-8">
              <span className="text-4xl font-bold">Contact us</span>
            </p>
            <ul className="mt-8 space-y-4">
              <li>Everything in Pro</li>
              <li>Custom integrations</li>
              <li>Dedicated support</li>
            </ul>
          </div>
        </div>
      </div>
    </div>
  );
}
