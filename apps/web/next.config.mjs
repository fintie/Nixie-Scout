const isGithubPages = process.env.GITHUB_PAGES === 'true'

const nextConfig = {
  experimental: {
    typedRoutes: true,
  },
  output: isGithubPages ? 'export' : undefined,
  images: {
    unoptimized: true,
  },
}

export default nextConfig
