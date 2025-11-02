export default function Home() {
  return (
    <main className="flex min-h-screen flex-col items-center justify-center p-24">
      <div className="text-center">
        <h1 className="text-4xl font-bold mb-4">Podcast Clip Generator</h1>
        <p className="text-lg text-muted-foreground mb-8">
          Transform your podcast episodes into engaging social media clips
        </p>
        <div className="flex gap-4 justify-center">
          <a
            href="/upload"
            className="px-6 py-3 bg-primary text-primary-foreground rounded-lg hover:bg-primary/90 transition-colors"
          >
            Get Started
          </a>
        </div>
      </div>
    </main>
  );
}
