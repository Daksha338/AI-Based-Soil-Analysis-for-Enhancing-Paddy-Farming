import { useNavigate } from "react-router-dom";

export default function Home() {
  const navigate = useNavigate();

  const handleLanguageClick = (lang) => {
    console.log("Selected Language:", lang);
  };

  return (
    <div
      className="min-h-screen bg-cover bg-center relative p-6 flex flex-col items-center"
      style={{ backgroundImage: "url('/welcome.jpg')" }}
    >
      {/* Language Buttons at Top Right */}
      <div className="absolute top-6 right-6 flex gap-4">
        <button
          className="px-4 py-2 bg-blue-500 text-white rounded-full font-semibold shadow hover:bg-blue-600 transition transform hover:scale-105"
          onClick={() => handleLanguageClick("English")}
        >
          English
        </button>
        <button
          className="px-4 py-2 bg-red-500 text-white rounded-full font-semibold shadow hover:bg-red-600 transition transform hover:scale-105"
          onClick={() => handleLanguageClick("Hindi")}
        >
          हिंदी
        </button>
        <button
          className="px-4 py-2 bg-orange-500 text-white rounded-full font-semibold shadow hover:bg-orange-600 transition transform hover:scale-105"
          onClick={() => handleLanguageClick("Marathi")}
        >
          मराठी
        </button>
      </div>

      {/* Title at Top */}
      <h1 className="text-4xl sm:text-5xl font-extrabold text-[#5C4033] text-center mt-20 drop-shadow-lg max-w-3xl">
        Welcome to AI-based Soil Analysis for enhancing paddy farming
      </h1>

      {/* Spacer to push buttons to center */}
      <div className="flex-1 flex items-center justify-center">
        <div className="flex flex-col sm:flex-row gap-4">
          {/* Login Button with white border */}
          <button
            onClick={() => navigate("/login")}
            className="px-10 py-3 rounded-full bg-gray-800 text-white font-semibold shadow-lg hover:bg-gray-900 transform transition hover:scale-105 border-2 border-white"
          >
            Login
          </button>

          {/* Signup Button with black border */}
          <button
            onClick={() => navigate("/signup")}
            className="px-10 py-3 rounded-full bg-green-600 text-white font-semibold shadow-lg hover:bg-green-700 transform transition hover:scale-105 border-2 border-black"
          >
            Signup
          </button>
        </div>
      </div>
    </div>
  );
}
