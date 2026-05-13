import React, { useState, useEffect } from 'react';
import Cookies from 'js-cookie';

function App() {
  const [username, setUsername] = useState('');
  const [savedUser, setSavedUser] = useState('');

  useEffect(() => {
    const userCookie = Cookies.get('username');
    if (userCookie) {
      setSavedUser(userCookie);
    }
  }, []);

  const saveCookie = () => {
    Cookies.set('username', username, { expires: 7 }); // Expires in 7 days
    setSavedUser(username);
    setUsername('');
    alert("Cookie Saved!");
  };

  const deleteCookie = () => {
    Cookies.remove('username');
    setSavedUser('');
    alert("Cookie Deleted!");
  };

  return (
    <div style={{fontFamily: 'Arial', padding: '50px', textAlign: 'center'}}>
      <h2>React Cookies Demonstration</h2>
      
      <div style={{marginBottom: '20px', padding:'20px', background:'#f0f0f0', display:'inline-block', borderRadius:'8px'}}>
        {savedUser ? 
          <h3>Welcome back, <span style={{color:'green'}}>{savedUser}</span>!</h3> : 
          <h3>No user cookie found.</h3>
        }
      </div>
      <br/>
      <input 
        type="text" 
        value={username} 
        onChange={e => setUsername(e.target.value)} 
        placeholder="Enter your name"
        style={{padding:'10px', fontSize:'16px'}}
      />
      <br/><br/>
      <button onClick={saveCookie} style={{padding:'10px 20px', marginRight:'10px', background:'green', color:'white', border:'none', borderRadius:'4px'}}>Save Cookie</button>
      <button onClick={deleteCookie} style={{padding:'10px 20px', background:'red', color:'white', border:'none', borderRadius:'4px'}}>Delete Cookie</button>
    </div>
  );
}
export default App;
