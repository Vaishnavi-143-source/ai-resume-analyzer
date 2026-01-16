interface ResultCardProps {
  caption: string;
}

export default function ResultCard({ caption }: ResultCardProps) {
  const copyToClipboard = () => {
    navigator.clipboard.writeText(caption);
    alert('Caption copied to clipboard!');
  };

  return (
    <div className="bg-gray-50 p-4 rounded-md">
      <p className="text-gray-800 mb-4">{caption}</p>
      <button
        onClick={copyToClipboard}
        className="bg-green-600 text-white py-2 px-4 rounded-md hover:bg-green-700"
      >
        Copy Caption
      </button>
    </div>
  );
}
