// Owner tool: node make_code.js PRO-M 123456789012
// Prints the activation code to send a customer AFTER you see the payment in your PhonePe app.
// The salt MUST match PAY.salt in index.html. Change both to your own secret word.
const salt='bq-change-this-salt';
const h53=(s,seed=0)=>{let h1=0xdeadbeef^seed,h2=0x41c6ce57^seed;for(let i=0,c;i<s.length;i++){c=s.charCodeAt(i);h1=Math.imul(h1^c,2654435761);h2=Math.imul(h2^c,1597334677)}h1=Math.imul(h1^(h1>>>16),2246822507)^Math.imul(h2^(h2>>>13),3266489909);h2=Math.imul(h2^(h2>>>16),2246822507)^Math.imul(h1^(h1>>>13),3266489909);return 4294967296*(2097151&h2)+(h1>>>0)};
const [plan,utr]=process.argv.slice(2);
if(!plan||!/^\d{12}$/.test(utr||''))throw new Error('Usage: node make_code.js PLAN 12-digit-UTR');
console.log('BQ-'+h53(salt+'|'+plan+'|'+utr).toString(36).toUpperCase().slice(-8).padStart(8,'0'));
