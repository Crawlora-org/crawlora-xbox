require "json"
require "net/http"
require "uri"

module Crawlora
  module Xbox
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"xbox-browse": {"bodyParam": null, "bodyRequired": false, "id": "xbox-browse", "method": "GET", "params": [{"description": "Opaque pagination cursor from a previous response's next_cursor", "in": "query", "name": "cursor", "type": "string"}, {"default": "relevance", "description": "Sort order", "enum": ["relevance", "release_date_desc", "most_popular", "price_asc", "price_desc", "most_wishlisted", "discount_desc", "title_asc", "title_desc"], "in": "query", "name": "sort", "type": "string"}, {"collectionFormat": "multi", "description": "Genre filter (repeatable)", "in": "query", "items": {"enum": ["Action & adventure", "Card & board", "Casino", "Classics", "Companion", "Educational", "Family & kids", "Fighting", "Multi-Player Online Battle Arena", "Music", "Other", "Platformer", "Puzzle & trivia", "Racing & flying", "Role playing", "Shooter", "Simulation", "Sports", "Strategy", "Tools", "Word"], "type": "string"}, "name": "genre", "type": "array"}, {"collectionFormat": "multi", "description": "Price-band filter (repeatable)", "in": "query", "items": {"enum": ["OnSale", "0", "0.01To5", "5To10", "10To20", "20To40", "40To60", "60To"], "type": "string"}, "name": "price", "type": "array"}, {"collectionFormat": "multi", "description": "Platform filter (repeatable)", "in": "query", "items": {"enum": ["XboxSeriesX|S", "XboxOne", "PC", "Handheld", "CloudGaming", "XboxPlayAnywhere"], "type": "string"}, "name": "platform", "type": "array"}, {"collectionFormat": "multi", "description": "Subscription filter, by the subscription's own product id (repeatable)", "in": "query", "items": {"enum": ["CFQ7TTC0KHS0", "CFQ7TTC0P85B", "CFQ7TTC0K5DJ", "CFQ7TTC0K6L8", "CFQ7TTC0KGQ8", "CFQ7TTC0K5DH", "CFQ7TTC0QH5H"], "type": "string"}, "name": "subscription", "type": "array"}, {"collectionFormat": "multi", "description": "ESRB age-rating filter (repeatable)", "in": "query", "items": {"enum": ["ESRB:EC", "ESRB:E", "ESRB:E10", "ESRB:T", "ESRB:M", "ESRB:AO", "ESRB:RPEveryone", "ESRB:RPMature", "ESRB:RPTeen", "ESRB:UR"], "type": "string"}, "name": "age_rating", "type": "array"}, {"collectionFormat": "multi", "description": "Multiplayer-mode filter (repeatable)", "in": "query", "items": {"enum": ["CrossPlatformMultiplayer", "CrossPlatformCoop", "SinglePlayer", "OnlineMultiplayerWithGold", "CoopSupportOnline", "CoopSupportLocal", "LocalMultiplayer"], "type": "string"}, "name": "multiplayer", "type": "array"}, {"collectionFormat": "multi", "description": "Technical-feature filter (repeatable)", "in": "query", "items": {"enum": ["CapabilityXboxEnhanced", "ConsoleGen9Optimized", "ConsoleCrossGen", "Capability4k", "CapabilityHDR", "60fps", "120fps", "RayTracing"], "type": "string"}, "name": "technical_features", "type": "array"}, {"collectionFormat": "multi", "description": "Handheld compatibility filter (repeatable)", "in": "query", "items": {"enum": ["VERIFIED", "PLAYABLE", "UNSUPPORTED", "UNKNOWN"], "type": "string"}, "name": "handheld_compatibility", "type": "array"}, {"collectionFormat": "multi", "description": "Supported-language filter, by BCP-47 tag (repeatable)", "in": "query", "items": {"enum": ["ar-SA", "zh-CN", "zh-TW", "cs-CZ", "da-DK", "nl-NL", "en-GB", "en-US", "fi-FI", "fr-FR", "de-DE", "el-GR", "he-IL", "hu-HU", "it-IT", "ja-JP", "ko-KR", "nb-NO", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "sk-SK", "es-MX", "es-ES", "sv-SE", "tr-TR"], "type": "string"}, "name": "supported_language", "type": "array"}, {"collectionFormat": "multi", "description": "Accessibility-feature filter (repeatable)", "in": "query", "items": {"enum": ["AccessibilityOnLaunch", "AdjustableDifficulty", "OnDemandTutorials", "Pausable", "ProgressSavingOptions", "MonoSound", "CustomVolumeControls", "NarratedGameMenus", "StereoSound", "SpatialAudio", "SteadyCamera", "ContrastOptions", "ColorOptions", "SubtitleOptions", "AdjustableTextSize", "AdjustableInputSensitivity", "BasicInputRemapping", "TtsSttCommunications", "InputRemapping", "PlayableWithButtonsOnly", "FullKeyboardSupport", "PlayableWithMouseOnly", "PlayableWithTouchOnly", "NoButtonHolds", "PlayableWithoutMotionControls", "NoQuickTimeEvents", "PlayableWithoutTouchControls", "SingleStickGameplay", "StickInversion"], "type": "string"}, "name": "accessibility", "type": "array"}, {"default": "en-US", "description": "Display locale (BCP-47)", "in": "query", "name": "locale", "type": "string"}], "path": "/xbox/browse", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cursor", "type": "string"}, {"enum": ["relevance", "release_date_desc", "most_popular", "price_asc", "price_desc", "most_wishlisted", "discount_desc", "title_asc", "title_desc"], "in": "query", "name": "sort", "type": "string"}, {"collectionFormat": "multi", "enum": ["Action & adventure", "Card & board", "Casino", "Classics", "Companion", "Educational", "Family & kids", "Fighting", "Multi-Player Online Battle Arena", "Music", "Other", "Platformer", "Puzzle & trivia", "Racing & flying", "Role playing", "Shooter", "Simulation", "Sports", "Strategy", "Tools", "Word"], "in": "query", "name": "genre", "type": "array"}, {"collectionFormat": "multi", "enum": ["OnSale", "0", "0.01To5", "5To10", "10To20", "20To40", "40To60", "60To"], "in": "query", "name": "price", "type": "array"}, {"collectionFormat": "multi", "enum": ["XboxSeriesX|S", "XboxOne", "PC", "Handheld", "CloudGaming", "XboxPlayAnywhere"], "in": "query", "name": "platform", "type": "array"}, {"collectionFormat": "multi", "enum": ["CFQ7TTC0KHS0", "CFQ7TTC0P85B", "CFQ7TTC0K5DJ", "CFQ7TTC0K6L8", "CFQ7TTC0KGQ8", "CFQ7TTC0K5DH", "CFQ7TTC0QH5H"], "in": "query", "name": "subscription", "type": "array"}, {"collectionFormat": "multi", "enum": ["ESRB:EC", "ESRB:E", "ESRB:E10", "ESRB:T", "ESRB:M", "ESRB:AO", "ESRB:RPEveryone", "ESRB:RPMature", "ESRB:RPTeen", "ESRB:UR"], "in": "query", "name": "age_rating", "type": "array"}, {"collectionFormat": "multi", "enum": ["CrossPlatformMultiplayer", "CrossPlatformCoop", "SinglePlayer", "OnlineMultiplayerWithGold", "CoopSupportOnline", "CoopSupportLocal", "LocalMultiplayer"], "in": "query", "name": "multiplayer", "type": "array"}, {"collectionFormat": "multi", "enum": ["CapabilityXboxEnhanced", "ConsoleGen9Optimized", "ConsoleCrossGen", "Capability4k", "CapabilityHDR", "60fps", "120fps", "RayTracing"], "in": "query", "name": "technical_features", "type": "array"}, {"collectionFormat": "multi", "enum": ["VERIFIED", "PLAYABLE", "UNSUPPORTED", "UNKNOWN"], "in": "query", "name": "handheld_compatibility", "type": "array"}, {"collectionFormat": "multi", "enum": ["ar-SA", "zh-CN", "zh-TW", "cs-CZ", "da-DK", "nl-NL", "en-GB", "en-US", "fi-FI", "fr-FR", "de-DE", "el-GR", "he-IL", "hu-HU", "it-IT", "ja-JP", "ko-KR", "nb-NO", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "sk-SK", "es-MX", "es-ES", "sv-SE", "tr-TR"], "in": "query", "name": "supported_language", "type": "array"}, {"collectionFormat": "multi", "enum": ["AccessibilityOnLaunch", "AdjustableDifficulty", "OnDemandTutorials", "Pausable", "ProgressSavingOptions", "MonoSound", "CustomVolumeControls", "NarratedGameMenus", "StereoSound", "SpatialAudio", "SteadyCamera", "ContrastOptions", "ColorOptions", "SubtitleOptions", "AdjustableTextSize", "AdjustableInputSensitivity", "BasicInputRemapping", "TtsSttCommunications", "InputRemapping", "PlayableWithButtonsOnly", "FullKeyboardSupport", "PlayableWithMouseOnly", "PlayableWithTouchOnly", "NoButtonHolds", "PlayableWithoutMotionControls", "NoQuickTimeEvents", "PlayableWithoutTouchControls", "SingleStickGameplay", "StickInversion"], "in": "query", "name": "accessibility", "type": "array"}, {"in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "xbox-collection": {"bodyParam": null, "bodyRequired": false, "id": "xbox-collection", "method": "GET", "params": [{"description": "Curated collection to fetch", "enum": ["TopFreeGames", "TopPaidGames", "OptimizedSeriesXS", "XboxPlayAnywhere"], "in": "query", "name": "id", "required": true, "type": "string", "x-example": "TopFreeGames"}, {"description": "Opaque pagination cursor from a previous response's next_cursor", "in": "query", "name": "cursor", "type": "string"}, {"default": "en-US", "description": "Display locale (BCP-47)", "in": "query", "name": "locale", "type": "string"}], "path": "/xbox/collection", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["TopFreeGames", "TopPaidGames", "OptimizedSeriesXS", "XboxPlayAnywhere"], "in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "cursor", "type": "string"}, {"in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "xbox-game": {"bodyParam": null, "bodyRequired": false, "id": "xbox-game", "method": "GET", "params": [{"description": "Xbox catalog product id", "in": "query", "name": "product_id", "required": true, "type": "string", "x-example": "9PK3G146XXVF"}, {"default": "en-US", "description": "Display locale (BCP-47)", "in": "query", "name": "locale", "type": "string"}], "path": "/xbox/game", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "product_id", "required": true, "type": "string"}, {"in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "xbox-reviews": {"bodyParam": null, "bodyRequired": false, "id": "xbox-reviews", "method": "GET", "params": [{"description": "Xbox catalog product id", "in": "query", "name": "product_id", "required": true, "type": "string", "x-example": "BT5P2X999VH2"}, {"default": 10, "description": "Number of reviews to return (1-25)", "in": "query", "name": "item_count", "type": "integer"}, {"default": "MostHelpful", "description": "Review sort order", "enum": ["MostHelpful", "MostRecent"], "in": "query", "name": "order_by", "type": "string"}, {"description": "Only return reviews with this exact star rating (1-5); omit for all ratings", "in": "query", "name": "star_filter", "type": "integer"}, {"default": "en-US", "description": "Display locale (BCP-47)", "in": "query", "name": "locale", "type": "string"}], "path": "/xbox/reviews", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "product_id", "required": true, "type": "string"}, {"in": "query", "name": "item_count", "type": "integer"}, {"enum": ["MostHelpful", "MostRecent"], "in": "query", "name": "order_by", "type": "string"}, {"in": "query", "name": "star_filter", "type": "integer"}, {"in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "xbox-search": {"bodyParam": null, "bodyRequired": false, "id": "xbox-search", "method": "GET", "params": [{"description": "Search keyword", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "halo"}, {"default": "games", "description": "Result category", "enum": ["games", "addons", "hardware"], "in": "query", "name": "category", "type": "string"}, {"description": "Opaque pagination cursor from a previous response's next_cursor", "in": "query", "name": "cursor", "type": "string"}, {"default": "relevance", "description": "Sort order", "enum": ["relevance", "release_date_desc", "most_popular", "price_asc", "price_desc", "most_wishlisted", "discount_desc", "title_asc", "title_desc"], "in": "query", "name": "sort", "type": "string"}, {"collectionFormat": "multi", "description": "Genre filter (repeatable)", "in": "query", "items": {"enum": ["Action & adventure", "Card & board", "Casino", "Classics", "Companion", "Educational", "Family & kids", "Fighting", "Multi-Player Online Battle Arena", "Music", "Other", "Platformer", "Puzzle & trivia", "Racing & flying", "Role playing", "Shooter", "Simulation", "Sports", "Strategy", "Tools", "Word"], "type": "string"}, "name": "genre", "type": "array"}, {"collectionFormat": "multi", "description": "Price-band filter (repeatable)", "in": "query", "items": {"enum": ["OnSale", "0", "0.01To5", "5To10", "10To20", "20To40", "40To60", "60To"], "type": "string"}, "name": "price", "type": "array"}, {"collectionFormat": "multi", "description": "Platform filter (repeatable)", "in": "query", "items": {"enum": ["XboxSeriesX|S", "XboxOne", "PC", "Handheld", "CloudGaming", "XboxPlayAnywhere"], "type": "string"}, "name": "platform", "type": "array"}, {"collectionFormat": "multi", "description": "Subscription filter, by the subscription's own product id (repeatable)", "in": "query", "items": {"enum": ["CFQ7TTC0KHS0", "CFQ7TTC0P85B", "CFQ7TTC0K5DJ", "CFQ7TTC0K6L8", "CFQ7TTC0KGQ8", "CFQ7TTC0K5DH", "CFQ7TTC0QH5H"], "type": "string"}, "name": "subscription", "type": "array"}, {"collectionFormat": "multi", "description": "ESRB age-rating filter (repeatable)", "in": "query", "items": {"enum": ["ESRB:EC", "ESRB:E", "ESRB:E10", "ESRB:T", "ESRB:M", "ESRB:AO", "ESRB:RPEveryone", "ESRB:RPMature", "ESRB:RPTeen", "ESRB:UR"], "type": "string"}, "name": "age_rating", "type": "array"}, {"collectionFormat": "multi", "description": "Multiplayer-mode filter (repeatable)", "in": "query", "items": {"enum": ["CrossPlatformMultiplayer", "CrossPlatformCoop", "SinglePlayer", "OnlineMultiplayerWithGold", "CoopSupportOnline", "CoopSupportLocal", "LocalMultiplayer"], "type": "string"}, "name": "multiplayer", "type": "array"}, {"collectionFormat": "multi", "description": "Technical-feature filter (repeatable)", "in": "query", "items": {"enum": ["CapabilityXboxEnhanced", "ConsoleGen9Optimized", "ConsoleCrossGen", "Capability4k", "CapabilityHDR", "60fps", "120fps", "RayTracing"], "type": "string"}, "name": "technical_features", "type": "array"}, {"collectionFormat": "multi", "description": "Handheld compatibility filter (repeatable)", "in": "query", "items": {"enum": ["VERIFIED", "PLAYABLE", "UNSUPPORTED", "UNKNOWN"], "type": "string"}, "name": "handheld_compatibility", "type": "array"}, {"collectionFormat": "multi", "description": "Supported-language filter, by BCP-47 tag (repeatable)", "in": "query", "items": {"enum": ["ar-SA", "zh-CN", "zh-TW", "cs-CZ", "da-DK", "nl-NL", "en-GB", "en-US", "fi-FI", "fr-FR", "de-DE", "el-GR", "he-IL", "hu-HU", "it-IT", "ja-JP", "ko-KR", "nb-NO", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "sk-SK", "es-MX", "es-ES", "sv-SE", "tr-TR"], "type": "string"}, "name": "supported_language", "type": "array"}, {"collectionFormat": "multi", "description": "Accessibility-feature filter (repeatable)", "in": "query", "items": {"enum": ["AccessibilityOnLaunch", "AdjustableDifficulty", "OnDemandTutorials", "Pausable", "ProgressSavingOptions", "MonoSound", "CustomVolumeControls", "NarratedGameMenus", "StereoSound", "SpatialAudio", "SteadyCamera", "ContrastOptions", "ColorOptions", "SubtitleOptions", "AdjustableTextSize", "AdjustableInputSensitivity", "BasicInputRemapping", "TtsSttCommunications", "InputRemapping", "PlayableWithButtonsOnly", "FullKeyboardSupport", "PlayableWithMouseOnly", "PlayableWithTouchOnly", "NoButtonHolds", "PlayableWithoutMotionControls", "NoQuickTimeEvents", "PlayableWithoutTouchControls", "SingleStickGameplay", "StickInversion"], "type": "string"}, "name": "accessibility", "type": "array"}, {"default": "en-US", "description": "Display locale (BCP-47)", "in": "query", "name": "locale", "type": "string"}], "path": "/xbox/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"enum": ["games", "addons", "hardware"], "in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "cursor", "type": "string"}, {"enum": ["relevance", "release_date_desc", "most_popular", "price_asc", "price_desc", "most_wishlisted", "discount_desc", "title_asc", "title_desc"], "in": "query", "name": "sort", "type": "string"}, {"collectionFormat": "multi", "enum": ["Action & adventure", "Card & board", "Casino", "Classics", "Companion", "Educational", "Family & kids", "Fighting", "Multi-Player Online Battle Arena", "Music", "Other", "Platformer", "Puzzle & trivia", "Racing & flying", "Role playing", "Shooter", "Simulation", "Sports", "Strategy", "Tools", "Word"], "in": "query", "name": "genre", "type": "array"}, {"collectionFormat": "multi", "enum": ["OnSale", "0", "0.01To5", "5To10", "10To20", "20To40", "40To60", "60To"], "in": "query", "name": "price", "type": "array"}, {"collectionFormat": "multi", "enum": ["XboxSeriesX|S", "XboxOne", "PC", "Handheld", "CloudGaming", "XboxPlayAnywhere"], "in": "query", "name": "platform", "type": "array"}, {"collectionFormat": "multi", "enum": ["CFQ7TTC0KHS0", "CFQ7TTC0P85B", "CFQ7TTC0K5DJ", "CFQ7TTC0K6L8", "CFQ7TTC0KGQ8", "CFQ7TTC0K5DH", "CFQ7TTC0QH5H"], "in": "query", "name": "subscription", "type": "array"}, {"collectionFormat": "multi", "enum": ["ESRB:EC", "ESRB:E", "ESRB:E10", "ESRB:T", "ESRB:M", "ESRB:AO", "ESRB:RPEveryone", "ESRB:RPMature", "ESRB:RPTeen", "ESRB:UR"], "in": "query", "name": "age_rating", "type": "array"}, {"collectionFormat": "multi", "enum": ["CrossPlatformMultiplayer", "CrossPlatformCoop", "SinglePlayer", "OnlineMultiplayerWithGold", "CoopSupportOnline", "CoopSupportLocal", "LocalMultiplayer"], "in": "query", "name": "multiplayer", "type": "array"}, {"collectionFormat": "multi", "enum": ["CapabilityXboxEnhanced", "ConsoleGen9Optimized", "ConsoleCrossGen", "Capability4k", "CapabilityHDR", "60fps", "120fps", "RayTracing"], "in": "query", "name": "technical_features", "type": "array"}, {"collectionFormat": "multi", "enum": ["VERIFIED", "PLAYABLE", "UNSUPPORTED", "UNKNOWN"], "in": "query", "name": "handheld_compatibility", "type": "array"}, {"collectionFormat": "multi", "enum": ["ar-SA", "zh-CN", "zh-TW", "cs-CZ", "da-DK", "nl-NL", "en-GB", "en-US", "fi-FI", "fr-FR", "de-DE", "el-GR", "he-IL", "hu-HU", "it-IT", "ja-JP", "ko-KR", "nb-NO", "pl-PL", "pt-BR", "pt-PT", "ru-RU", "sk-SK", "es-MX", "es-ES", "sv-SE", "tr-TR"], "in": "query", "name": "supported_language", "type": "array"}, {"collectionFormat": "multi", "enum": ["AccessibilityOnLaunch", "AdjustableDifficulty", "OnDemandTutorials", "Pausable", "ProgressSavingOptions", "MonoSound", "CustomVolumeControls", "NarratedGameMenus", "StereoSound", "SpatialAudio", "SteadyCamera", "ContrastOptions", "ColorOptions", "SubtitleOptions", "AdjustableTextSize", "AdjustableInputSensitivity", "BasicInputRemapping", "TtsSttCommunications", "InputRemapping", "PlayableWithButtonsOnly", "FullKeyboardSupport", "PlayableWithMouseOnly", "PlayableWithTouchOnly", "NoButtonHolds", "PlayableWithoutMotionControls", "NoQuickTimeEvents", "PlayableWithoutTouchControls", "SingleStickGameplay", "StickInversion"], "in": "query", "name": "accessibility", "type": "array"}, {"in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["xbox-browse", "xbox-collection", "xbox-game", "xbox-reviews", "xbox-search"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-xbox-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('browse') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('xbox-browse', params, response_type: response_type)
      end
      define_method('collection') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('xbox-collection', params, response_type: response_type)
      end
      define_method('game') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('xbox-game', params, response_type: response_type)
      end
      define_method('reviews') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('xbox-reviews', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('xbox-search', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
