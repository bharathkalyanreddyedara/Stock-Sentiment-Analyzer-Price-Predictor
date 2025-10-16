#!/usr/bin/env python3
"""
Test script to verify the search functionality
"""

def test_search_functionality():
    """Test the search functionality"""
    
    # Stock database for testing
    STOCK_DATABASE = {
        "AAPL": "Apple Inc.",
        "MSFT": "Microsoft Corporation",
        "GOOGL": "Alphabet Inc. (Google)",
        "AMZN": "Amazon.com Inc.",
        "TSLA": "Tesla Inc.",
        "RELIANCE.NS": "Reliance Industries Limited",
        "TCS.NS": "Tata Consultancy Services Limited",
        "HDFCBANK.NS": "HDFC Bank Limited",
        "BP.L": "BP p.l.c.",
        "HSBA.L": "HSBC Holdings plc",
    }
    
    def search_stocks(query):
        """Search stocks based on query"""
        query = query.upper().strip()
        if not query:
            return []
        
        results = []
        for ticker, name in STOCK_DATABASE.items():
            if query in ticker or query in name.upper():
                results.append((ticker, name))
        
        # Sort by relevance
        results.sort(key=lambda x: (
            not x[0].startswith(query),
            not query in x[0],
            not query in x[1].upper()
        ))
        
        return results[:10]
    
    # Test cases
    test_queries = [
        "AAPL",
        "Apple",
        "MSFT",
        "Microsoft",
        "RELIANCE",
        "Reliance",
        "BP",
        "HSBC",
        "BANK",
        "TECH",
        "XYZ"  # Should return no results
    ]
    
    print("🧪 Testing Search Functionality...")
    print("=" * 50)
    
    for query in test_queries:
        print(f"\n🔍 Searching for: '{query}'")
        results = search_stocks(query)
        
        if results:
            print(f"✅ Found {len(results)} results:")
            for ticker, name in results[:3]:  # Show first 3 results
                print(f"   • {ticker} - {name}")
            if len(results) > 3:
                print(f"   ... and {len(results) - 3} more")
        else:
            print("❌ No results found")
    
    print("\n" + "=" * 50)
    print("🎯 Search Test Complete!")
    print("\n💡 Search Tips:")
    print("- Search by ticker symbol: 'AAPL', 'MSFT', 'TSLA'")
    print("- Search by company name: 'Apple', 'Microsoft', 'Tesla'")
    print("- Search by partial name: 'Bank', 'Tech', 'Pharma'")
    print("- Search by market: '.NS' for India, '.L' for UK")

if __name__ == "__main__":
    test_search_functionality() 