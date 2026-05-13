import React from 'react';
export default function Registration() {
    return (
        <div style={{padding:'40px', maxWidth:'400px', margin:'auto', textAlign:'center'}}>
            <h2>📝 New Student Registration</h2>
            <input type="text" placeholder="Full Legal Name" style={{width:'100%', padding:'10px', marginBottom:'15px'}}/><br/>
            <input type="email" placeholder="Campus Email" style={{width:'100%', padding:'10px', marginBottom:'15px'}}/><br/>
            <input type="password" placeholder="Create Password" style={{width:'100%', padding:'10px', marginBottom:'15px'}}/><br/>
            <button style={{width:'100%', padding:'10px', background:'#27ae60', color:'white', border:'none', cursor:'pointer'}}>Enroll</button>
        </div>
    );
}