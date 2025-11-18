import React from 'react';
import Guests from './pages/Guests';
import Events from './pages/Events';
import Analytics from './pages/Analytics';

function App() {
  return (
    <div>
      <h1>Contact & Event Management</h1>
      <Guests />
      <Events />
      <Analytics />
    </div>
  );
}

export default App;
