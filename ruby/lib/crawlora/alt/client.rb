require "json"
require "net/http"
require "uri"

module Crawlora
  module Alt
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
      {"alt-asset": {"bodyParam": null, "bodyRequired": false, "id": "alt-asset", "method": "GET", "params": [{"description": "The card design's asset id, from a Search/SoldListings/CardSearch result's asset_id field", "in": "query", "name": "asset_id", "required": true, "type": "string", "x-example": "c3156728-e7eb-11ea-a6f0-02d4568f26ba"}], "path": "/alt/asset", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "asset_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "alt-auctions": {"bodyParam": null, "bodyRequired": false, "id": "alt-auctions", "method": "GET", "params": [{"description": "Free-text search across item name, subject, brand, and variety. Omit or pass * to browse every current Alt auction.", "in": "query", "name": "q", "type": "string", "x-example": "michael jordan"}, {"description": "Comma-separated card category filter", "enum": ["BASEBALL_CARDS", "POKEMON_CARDS", "FOOTBALL_CARDS", "BASKETBALL_CARDS", "POP-CULTURE_CARDS", "HOCKEY_CARDS", "SOCCER_CARDS", "ONE_PIECE_CARDS", "OTHER_CARDS", "TCG_CARDS", "COMBAT_SPORTS_CARDS", "RACING_CARDS", "MAGIC_CARDS", "YUGIOH_CARDS", "GOLF_CARDS", "TENNIS_CARDS"], "in": "query", "name": "category", "type": "string"}, {"description": "Comma-separated grading company filter", "enum": ["PSA", "CGC", "BGS", "CSG", "SGC", "PSA/DNA", "BVG", "BCCG", "Factory Sealed", "BAS", "AUTHENTIC", "TAG", "RELABEL", "RECASE", "JSA/BVG", "REVIEW", "INTERNAL", "NEW/", "BULK", "OTHERS", "UNGRADED"], "in": "query", "name": "grading_company", "type": "string"}, {"description": "Result order. Default recommended.", "enum": ["recommended", "alt_value_desc", "alt_value_asc", "price_desc", "price_asc", "watched_desc", "ending_soonest_asc", "timestamp_desc"], "in": "query", "name": "sort", "type": "string"}, {"description": "1-based page number, default 1", "in": "query", "name": "page", "type": "integer"}, {"description": "Results per page, default 24, max 100", "in": "query", "name": "per_page", "type": "integer"}], "path": "/alt/auctions", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"enum": ["BASEBALL_CARDS", "POKEMON_CARDS", "FOOTBALL_CARDS", "BASKETBALL_CARDS", "POP-CULTURE_CARDS", "HOCKEY_CARDS", "SOCCER_CARDS", "ONE_PIECE_CARDS", "OTHER_CARDS", "TCG_CARDS", "COMBAT_SPORTS_CARDS", "RACING_CARDS", "MAGIC_CARDS", "YUGIOH_CARDS", "GOLF_CARDS", "TENNIS_CARDS"], "in": "query", "name": "category", "type": "string"}, {"enum": ["PSA", "CGC", "BGS", "CSG", "SGC", "PSA/DNA", "BVG", "BCCG", "Factory Sealed", "BAS", "AUTHENTIC", "TAG", "RELABEL", "RECASE", "JSA/BVG", "REVIEW", "INTERNAL", "NEW/", "BULK", "OTHERS", "UNGRADED"], "in": "query", "name": "grading_company", "type": "string"}, {"enum": ["recommended", "alt_value_desc", "alt_value_asc", "price_desc", "price_asc", "watched_desc", "ending_soonest_asc", "timestamp_desc"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "alt-card-search": {"bodyParam": null, "bodyRequired": false, "id": "alt-card-search", "method": "GET", "params": [{"description": "Free-text search across card name, subject, brand, and variety", "in": "query", "name": "q", "type": "string", "x-example": "michael jordan"}, {"description": "1-based page number, default 1", "in": "query", "name": "page", "type": "integer"}, {"description": "Results per page, default 24, max 100", "in": "query", "name": "per_page", "type": "integer"}], "path": "/alt/card-search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "alt-categories": {"bodyParam": null, "bodyRequired": false, "id": "alt-categories", "method": "GET", "params": [], "path": "/alt/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "alt-listing": {"bodyParam": null, "bodyRequired": false, "id": "alt-listing", "method": "GET", "params": [{"description": "The listing's id, from a Search/Auctions result's id field, or a sold-listings result's listing_id for a completed sale on Alt itself", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "58e5a6a5-a7ad-417f-8cda-ceffb226928c"}, {"description": "The listing's listing_type from the same Search/Auctions result", "enum": ["AUCTION", "FIXED_PRICE", "EXTERNAL_AUCTION", "EXTERNAL_FIXED_PRICE"], "in": "query", "name": "listing_type", "required": true, "type": "string", "x-example": "AUCTION"}], "path": "/alt/listing", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"enum": ["AUCTION", "FIXED_PRICE", "EXTERNAL_AUCTION", "EXTERNAL_FIXED_PRICE"], "in": "query", "name": "listing_type", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "alt-market-trends": {"bodyParam": null, "bodyRequired": false, "id": "alt-market-trends", "method": "GET", "params": [{"description": "Optional exact category filter -- must match one of the categories present in the live response (a subset of alt-categories' category list; Alt only publishes a trend index for its own tracked sports categories). Omit to get every tracked category.", "in": "query", "name": "category", "type": "string", "x-example": "BASKETBALL_CARDS"}], "path": "/alt/market-trends", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category", "type": "string"}], "security": ["ApiKeyAuth"]}, "alt-search": {"bodyParam": null, "bodyRequired": false, "id": "alt-search", "method": "GET", "params": [{"description": "Free-text search across item name, subject, brand, and variety. Omit or pass * to browse everything.", "in": "query", "name": "q", "type": "string", "x-example": "michael jordan"}, {"description": "Comma-separated card category filter", "enum": ["BASEBALL_CARDS", "POKEMON_CARDS", "FOOTBALL_CARDS", "BASKETBALL_CARDS", "POP-CULTURE_CARDS", "HOCKEY_CARDS", "SOCCER_CARDS", "ONE_PIECE_CARDS", "OTHER_CARDS", "TCG_CARDS", "COMBAT_SPORTS_CARDS", "RACING_CARDS", "MAGIC_CARDS", "YUGIOH_CARDS", "GOLF_CARDS", "TENNIS_CARDS"], "in": "query", "name": "category", "type": "string"}, {"description": "Comma-separated source auction house filter", "enum": ["eBay", "Fanatics Collect", "Alt", "Pristine Auction", "Goldin", "CardHobby", "Memory Lane"], "in": "query", "name": "auction_house", "type": "string"}, {"description": "Comma-separated grading company filter", "enum": ["PSA", "CGC", "BGS", "CSG", "SGC", "PSA/DNA", "BVG", "BCCG", "Factory Sealed", "BAS", "AUTHENTIC", "TAG", "RELABEL", "RECASE", "JSA/BVG", "REVIEW", "INTERNAL", "NEW/", "BULK", "OTHERS", "UNGRADED"], "in": "query", "name": "grading_company", "type": "string"}, {"description": "Comma-separated listing type filter. Omit to search auctions and fixed-price listings from every source together.", "enum": ["AUCTION", "FIXED_PRICE", "EXTERNAL_AUCTION", "EXTERNAL_FIXED_PRICE"], "in": "query", "name": "listing_type", "type": "string"}, {"description": "Result order. Default recommended.", "enum": ["recommended", "alt_value_desc", "alt_value_asc", "price_desc", "price_asc", "watched_desc", "ending_soonest_asc", "timestamp_desc"], "in": "query", "name": "sort", "type": "string"}, {"description": "1-based page number, default 1", "in": "query", "name": "page", "type": "integer"}, {"description": "Results per page, default 24, max 100", "in": "query", "name": "per_page", "type": "integer"}], "path": "/alt/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"enum": ["BASEBALL_CARDS", "POKEMON_CARDS", "FOOTBALL_CARDS", "BASKETBALL_CARDS", "POP-CULTURE_CARDS", "HOCKEY_CARDS", "SOCCER_CARDS", "ONE_PIECE_CARDS", "OTHER_CARDS", "TCG_CARDS", "COMBAT_SPORTS_CARDS", "RACING_CARDS", "MAGIC_CARDS", "YUGIOH_CARDS", "GOLF_CARDS", "TENNIS_CARDS"], "in": "query", "name": "category", "type": "string"}, {"enum": ["eBay", "Fanatics Collect", "Alt", "Pristine Auction", "Goldin", "CardHobby", "Memory Lane"], "in": "query", "name": "auction_house", "type": "string"}, {"enum": ["PSA", "CGC", "BGS", "CSG", "SGC", "PSA/DNA", "BVG", "BCCG", "Factory Sealed", "BAS", "AUTHENTIC", "TAG", "RELABEL", "RECASE", "JSA/BVG", "REVIEW", "INTERNAL", "NEW/", "BULK", "OTHERS", "UNGRADED"], "in": "query", "name": "grading_company", "type": "string"}, {"enum": ["AUCTION", "FIXED_PRICE", "EXTERNAL_AUCTION", "EXTERNAL_FIXED_PRICE"], "in": "query", "name": "listing_type", "type": "string"}, {"enum": ["recommended", "alt_value_desc", "alt_value_asc", "price_desc", "price_asc", "watched_desc", "ending_soonest_asc", "timestamp_desc"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "alt-sold-listings": {"bodyParam": null, "bodyRequired": false, "id": "alt-sold-listings", "method": "GET", "params": [{"description": "Free-text search across item name, subject, brand, and variety. Omit or pass * to browse the most recent sales.", "in": "query", "name": "q", "type": "string", "x-example": "michael jordan"}, {"description": "Comma-separated card category filter", "enum": ["BASEBALL_CARDS", "POKEMON_CARDS", "FOOTBALL_CARDS", "BASKETBALL_CARDS", "POP-CULTURE_CARDS", "HOCKEY_CARDS", "SOCCER_CARDS", "ONE_PIECE_CARDS", "OTHER_CARDS", "TCG_CARDS", "COMBAT_SPORTS_CARDS", "RACING_CARDS", "MAGIC_CARDS", "YUGIOH_CARDS", "GOLF_CARDS", "TENNIS_CARDS"], "in": "query", "name": "category", "type": "string"}, {"description": "Comma-separated source auction house filter. Pass Alt to see only Alt's own completed auctions.", "enum": ["eBay", "Fanatics Collect", "Alt", "Pristine Auction", "Goldin", "CardHobby", "Memory Lane"], "in": "query", "name": "auction_house", "type": "string"}, {"description": "Comma-separated grading company filter", "enum": ["PSA", "CGC", "BGS", "CSG", "SGC", "PSA/DNA", "BVG", "BCCG", "Factory Sealed", "BAS", "AUTHENTIC", "TAG", "RELABEL", "RECASE", "JSA/BVG", "REVIEW", "INTERNAL", "NEW/", "BULK", "OTHERS", "UNGRADED"], "in": "query", "name": "grading_company", "type": "string"}, {"description": "Comma-separated listing type filter. AUCTION and FIXED_PRICE are Alt's own sales; EXTERNAL_AUCTION and EXTERNAL_FIXED_PRICE are aggregated from other houses.", "enum": ["AUCTION", "FIXED_PRICE", "EXTERNAL_AUCTION", "EXTERNAL_FIXED_PRICE"], "in": "query", "name": "listing_type", "type": "string"}, {"description": "Comma-separated grade filter. Combine with grading_company to pin a grade such as PSA 10.", "enum": ["1", "1.5", "2", "2.5", "3", "3.5", "4", "4.5", "5", "5.5", "6", "6.5", "7", "7.5", "8", "8.5", "9", "9.5", "10", "Auth", "PRI", "BL"], "in": "query", "name": "grade", "type": "string"}, {"description": "Exact match on the card's subject (player or character name), case-insensitive", "in": "query", "name": "subject", "type": "string", "x-example": "Michael Jordan"}, {"description": "Exact match on the card's brand (set name), case-insensitive", "in": "query", "name": "brand", "type": "string", "x-example": "Pokemon Base Set"}, {"description": "Exact match on the card number within its set, case-insensitive", "in": "query", "name": "card_number", "type": "string", "x-example": "GG35"}, {"description": "Only sales on or after this UTC date, YYYY-MM-DD. The index is a rolling 90-day window, so earlier dates return nothing.", "in": "query", "name": "sold_from", "type": "string", "x-example": "2026-11-01"}, {"description": "Only sales on or before this UTC date, YYYY-MM-DD", "in": "query", "name": "sold_to", "type": "string", "x-example": "2026-11-03"}, {"description": "Only sales Alt added to its index at or after this time, RFC 3339 or Unix seconds. Pass the largest added_at you already hold and de-duplicate on id to read only what is new.", "in": "query", "name": "added_from", "type": "string", "x-example": "2026-11-04T00:00:00Z"}, {"description": "Only sales Alt added to its index at or before this time, RFC 3339 or Unix seconds", "in": "query", "name": "added_to", "type": "string", "x-example": "2026-11-04T12:00:00Z"}, {"description": "Minimum card year, inclusive. Cards with an unknown year are never matched by a year filter.", "in": "query", "name": "year_min", "type": "integer", "x-example": 2020}, {"description": "Maximum card year, inclusive. Cards with an unknown year are never matched by a year filter.", "in": "query", "name": "year_max", "type": "integer", "x-example": 2023}, {"description": "Minimum sale price in US dollars, inclusive", "in": "query", "name": "price_min", "type": "number", "x-example": 100}, {"description": "Maximum sale price in US dollars, inclusive", "in": "query", "name": "price_max", "type": "number", "x-example": 5000}, {"description": "Minimum grading population, inclusive. Cards with an unknown population are never matched by a pop filter.", "in": "query", "name": "pop_min", "type": "integer", "x-example": 1}, {"description": "Maximum grading population, inclusive, for example 10 for low-pop cards. Cards with an unknown population are never matched. 0 or omitted means no maximum.", "in": "query", "name": "pop_max", "type": "integer", "x-example": 10}, {"description": "Serial-numbered cards (true) or cards without a serial number (false)", "in": "query", "name": "has_serial", "type": "boolean"}, {"description": "Cards with a stated print run (true) or without one (false)", "in": "query", "name": "has_print_run", "type": "boolean"}, {"description": "Rookie-year cards (true) or other cards (false)", "in": "query", "name": "rookie_year_card", "type": "boolean"}, {"description": "Result order. Default recommended is Alt's relevance order. An explicit sort replaces text relevance. year_asc and pop_asc list unknown values (0) first.", "enum": ["recommended", "sold_date_desc", "sold_date_asc", "added_desc", "added_asc", "price_desc", "price_asc", "pop_desc", "pop_asc", "year_desc", "year_asc"], "in": "query", "name": "sort", "type": "string"}, {"description": "1-based page number, default 1", "in": "query", "name": "page", "type": "integer"}, {"description": "Results per page, default 24, max 250", "in": "query", "name": "per_page", "type": "integer"}], "path": "/alt/sold-listings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"enum": ["BASEBALL_CARDS", "POKEMON_CARDS", "FOOTBALL_CARDS", "BASKETBALL_CARDS", "POP-CULTURE_CARDS", "HOCKEY_CARDS", "SOCCER_CARDS", "ONE_PIECE_CARDS", "OTHER_CARDS", "TCG_CARDS", "COMBAT_SPORTS_CARDS", "RACING_CARDS", "MAGIC_CARDS", "YUGIOH_CARDS", "GOLF_CARDS", "TENNIS_CARDS"], "in": "query", "name": "category", "type": "string"}, {"enum": ["eBay", "Fanatics Collect", "Alt", "Pristine Auction", "Goldin", "CardHobby", "Memory Lane"], "in": "query", "name": "auction_house", "type": "string"}, {"enum": ["PSA", "CGC", "BGS", "CSG", "SGC", "PSA/DNA", "BVG", "BCCG", "Factory Sealed", "BAS", "AUTHENTIC", "TAG", "RELABEL", "RECASE", "JSA/BVG", "REVIEW", "INTERNAL", "NEW/", "BULK", "OTHERS", "UNGRADED"], "in": "query", "name": "grading_company", "type": "string"}, {"enum": ["AUCTION", "FIXED_PRICE", "EXTERNAL_AUCTION", "EXTERNAL_FIXED_PRICE"], "in": "query", "name": "listing_type", "type": "string"}, {"enum": ["1", "1.5", "2", "2.5", "3", "3.5", "4", "4.5", "5", "5.5", "6", "6.5", "7", "7.5", "8", "8.5", "9", "9.5", "10", "Auth", "PRI", "BL"], "in": "query", "name": "grade", "type": "string"}, {"in": "query", "name": "subject", "type": "string"}, {"in": "query", "name": "brand", "type": "string"}, {"in": "query", "name": "card_number", "type": "string"}, {"in": "query", "name": "sold_from", "type": "string"}, {"in": "query", "name": "sold_to", "type": "string"}, {"in": "query", "name": "added_from", "type": "string"}, {"in": "query", "name": "added_to", "type": "string"}, {"in": "query", "name": "year_min", "type": "integer"}, {"in": "query", "name": "year_max", "type": "integer"}, {"in": "query", "name": "price_min", "type": "number"}, {"in": "query", "name": "price_max", "type": "number"}, {"in": "query", "name": "pop_min", "type": "integer"}, {"in": "query", "name": "pop_max", "type": "integer"}, {"in": "query", "name": "has_serial", "type": "boolean"}, {"in": "query", "name": "has_print_run", "type": "boolean"}, {"in": "query", "name": "rookie_year_card", "type": "boolean"}, {"enum": ["recommended", "sold_date_desc", "sold_date_asc", "added_desc", "added_asc", "price_desc", "price_asc", "pop_desc", "pop_asc", "year_desc", "year_asc"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "alt-top-movers": {"bodyParam": null, "bodyRequired": false, "id": "alt-top-movers", "method": "GET", "params": [{"description": "Optional category filter for the leaderboard. Ignored when subject is set. Omit to rank movers across every category.", "in": "query", "name": "category", "type": "string", "x-example": "BASKETBALL_CARDS"}, {"description": "Optional exact player/subject name. Returns that subject's own trend per category instead of a leaderboard, and category is ignored.", "in": "query", "name": "subject", "type": "string", "x-example": "Michael Jordan"}, {"description": "Max results, default 10, max 50", "in": "query", "name": "limit", "type": "integer"}], "path": "/alt/top-movers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "subject", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["alt-asset", "alt-auctions", "alt-card-search", "alt-categories", "alt-listing", "alt-market-trends", "alt-search", "alt-sold-listings", "alt-top-movers"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-alt-ruby/0.1.0", transport: nil)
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

            define_method('asset') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('alt-asset', params, response_type: response_type)
      end
      define_method('auctions') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('alt-auctions', params, response_type: response_type)
      end
      define_method('card_search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('alt-card-search', params, response_type: response_type)
      end
      define_method('categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('alt-categories', params, response_type: response_type)
      end
      define_method('listing') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('alt-listing', params, response_type: response_type)
      end
      define_method('market_trends') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('alt-market-trends', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('alt-search', params, response_type: response_type)
      end
      define_method('sold_listings') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('alt-sold-listings', params, response_type: response_type)
      end
      define_method('top_movers') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('alt-top-movers', params, response_type: response_type)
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
