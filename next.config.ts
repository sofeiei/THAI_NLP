/** @type {import('next').NextConfig} */
const nextConfig = {
  rewrites: async () => {
    return [
      {
        source: "/api/predict",
        destination: "/api/index.py",
      },
    ];
  },
};

export default nextConfig;
