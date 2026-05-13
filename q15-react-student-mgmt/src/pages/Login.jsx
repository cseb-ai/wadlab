import React from 'react';
export default function Login() {
    return (
        <div style={{padding:'40px', maxWidth:'400px', margin:'auto', textAlign:'center'}}>
            <h2>🔐 Secure Login</h2>
            <input type="text" placeholder="Student ID" style={{width:'100%', padding:'10px', marginBottom:'15px'}}/><br/>
            <input type="password" placeholder="Password" style={{width:'100%', padding:'10px', marginBottom:'15px'}}/><br/>
            <button style={{width:'100%', padding:'10px', background:'#2980b9', color:'white', border:'none', cursor:'pointer'}}>Sign In</button>
        </div>
    );
}