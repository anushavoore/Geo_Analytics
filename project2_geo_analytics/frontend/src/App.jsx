import React, { useEffect, useRef, useState } from "react";
import L from "leaflet";

const API = import.meta.env.VITE_API_URL || "http://localhost:8001";

export default function App() {
  const mapRef = useRef(null);
  const [rows, setRows] = useState([]);

  useEffect(()=>{
    const map = L.map("map").setView([39,-96], 4);
    L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {maxZoom:19}).addTo(map);
    mapRef.current = map;
    fetch(`${API}/api/analytics/coverage/`).then(r=>r.json()).then(data=>{
      setRows(data);
      const group = L.layerGroup().addTo(map);
      data.forEach(d=> L.circleMarker([d.centroid.lat, d.centroid.lng], {radius:8}).addTo(group).bindPopup(`${d.city}: ${d.count}`));
    });
  },[]);

  return (
    <div style={{padding:"1rem"}}>
      <h1>BigQuery-like Geospatial Analytics</h1>
      <div id="map"></div>
      <h2>Results</h2>
      <table>
        <thead><tr><th>City</th><th>Count</th><th>Centroid (lat,lng)</th></tr></thead>
        <tbody>
          {rows.map((r,i)=>(
            <tr key={i}>
              <td>{r.city}</td>
              <td>{r.count}</td>
              <td>{r.centroid.lat.toFixed(4)}, {r.centroid.lng.toFixed(4)}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
