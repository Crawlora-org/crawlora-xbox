require_relative "lib/crawlora/xbox/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-xbox"
  spec.version = Crawlora::Xbox::VERSION
  spec.summary = "Xbox API client for Crawlora (5 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Xbox API. Access Xbox Store search and browsing, collections, game details, and reviews. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=xbox-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-xbox", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-xbox/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
