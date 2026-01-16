import InputForm from '../components/InputForm';

export default function Home() {
  return (
    <div className="min-h-screen bg-gray-50 py-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-md mx-auto bg-white rounded-lg shadow-md p-6">
        <h1 className="text-2xl font-bold text-center mb-6">AI Caption Generator</h1>
        <p className="text-gray-600 text-center mb-6">
          Upload an image and let AI generate a creative caption for you.
        </p>
        <InputForm />
      </div>
    </div>
  );
}
