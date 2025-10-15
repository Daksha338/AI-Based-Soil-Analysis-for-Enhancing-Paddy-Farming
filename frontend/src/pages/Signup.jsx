import { useNavigate } from "react-router-dom";

export default function Signup() {
  const navigate = useNavigate();

  const handleSignup = (e) => {
    e.preventDefault();
    // TODO: Add signup logic
    alert("Account created successfully!");
    navigate("/login"); // redirect to login page
  };

  return (
    <div className="min-h-screen flex flex-col items-center justify-center bg-gray-100 p-8">
      <h2 className="text-3xl font-bold mb-6">Signup</h2>
      <form className="flex flex-col gap-4 w-80" onSubmit={handleSignup}>
        <input
          type="text"
          placeholder="Full Name"
          className="p-3 border rounded-lg"
          required
        />
        <input
          type="email"
          placeholder="Email"
          className="p-3 border rounded-lg"
          required
        />
        <input
          type="password"
          placeholder="Password"
          className="p-3 border rounded-lg"
          required
        />
        <button
          type="submit"
          className="p-3 bg-green-500 text-white rounded-lg hover:bg-green-600"
        >
          Signup
        </button>
      </form>
    </div>
  );
}
