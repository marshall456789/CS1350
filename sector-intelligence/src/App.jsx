
import { useState } from "react";
import "./App.css";

const API_URL =
  "https://jnhbi988lh.execute-api.us-east-1.amazonaws.com/default/query-sector-history";

const sectors = [
  { symbol: "XLC", name: "Communication Services" },
  { symbol: "XLY", name: "Consumer Discretionary" },
  { symbol: "XLP", name: "Consumer Staples" },
  { symbol: "XLE", name: "Energy" },
  { symbol: "XLF", name: "Financials" },
  { symbol: "XLV", name: "Health Care" },
  { symbol: "XLI", name: "Industrials" },
  { symbol: "XLB", name: "Materials" },
  { symbol: "XLRE", name: "Real Estate" },
  { symbol: "XLK", name: "Technology" },
  { symbol: "XLU", name: "Utilities" }
];

function App() {
  const [symbol, setSymbol] = useState("XLK");
  const [startDate, setStartDate] = useState("2026-01-01");
  const [endDate, setEndDate] = useState("2026-11-23");
  const [data, setData] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const searchSector = async () => {
    setLoading(true);
    setError("");
    setData([]);

    try {
      const params = new URLSearchParams({
        symbol,
        startDate,
        endDate
      });

      const response = await fetch(`${API_URL}?${params}`);
      const result = await response.json();

      if (!response.ok) {
        throw new Error(result.error || "Unable to retrieve sector data");
      }

      setData(result.data || []);
    } catch (err) {
      setError(err.message);
    }

    setLoading(false);
  };

  return (
    <div className="app">
      <header>
        <h1>Sector Intelligence</h1>
        <p>Market Sector Research Dashboard</p>
      </header>

      <main>
        <section className="search-panel">
          <h2>Sector Search</h2>

          <label>Select Sector</label>
          <select
            value={symbol}
            onChange={(e) => setSymbol(e.target.value)}
          >
            {sectors.map((sector) => (
              <option key={sector.symbol} value={sector.symbol}>
                {sector.symbol} - {sector.name}
              </option>
            ))}
          </select>

          <label>Start Date</label>
          <input
            type="date"
            value={startDate}
            onChange={(e) => setStartDate(e.target.value)}
          />

          <label>End Date</label>
          <input
            type="date"
            value={endDate}
            onChange={(e) => setEndDate(e.target.value)}
          />

          <button onClick={searchSector} disabled={loading}>
            {loading ? "Searching..." : "Search Sector"}
          </button>
        </section>

        <section className="results">
          <h2>Sector Results</h2>

          {error && <p className="error">{error}</p>}

          {!error && data.length === 0 && !loading && (
            <p>Select a sector and click Search Sector to view data.</p>
          )}

          {data.map((item, index) => (
            <div className="result-card" key={index}>
              <h3>{item.name}</h3>
              <p>Symbol: {item.symbol}</p>
              <p>Last Price: ${item.last}</p>
              <p>Change: {item.change_pct}</p>
              <p>Volume: {item.volume}</p>
              <p>Market Cap: {item.mktcapView}</p>
              <p>Date: {item.date}</p>
            </div>
          ))}
        </section>
      </main>
    </div>
  );
}

export default App;
