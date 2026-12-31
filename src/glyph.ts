import type {Kind} from './recipe'
const ray=(n:number,a:number,b:number,o=0)=>Array.from({length:n},(_,i)=>{const t=i/n*6.2832+o,c=Math.cos(t),s=Math.sin(t);return `M${(16+c*a).toFixed(1)} ${(16+s*a).toFixed(1)}L${(16+c*b).toFixed(1)} ${(16+s*b).toFixed(1)}`}).join('')
const G:Record<Kind,[string,string]>={peony:['Peony',ray(12,5,13)],willow:['Willow','M16 6C8 6 5 14 5 26M16 6c8 0 11 8 11 20M16 6c-4 1-6 9-6 21M16 6c4 1 6 9 6 21M16 6v22'],ring:['Ring','M4 16a12 6 -20 1 0 24 0a12 6 -20 1 0-24 0'+ray(6,1.5,4)],palm:['Palm','M16 29V13M16 13C11 6 6 8 4 14M16 13c5-7 10-5 12 1M16 13C12 5 9 4 7 5M16 13c4-8 7-9 9-8M16 13V3'],crackle:['Crackle',ray(7,3,7)+ray(9,11,12.5,.3)+ray(5,14.5,15,.1)],heart:['Heart','M16 27C4 18 4 8 10.500 7 14 6.500 16 10 16 11c0-1 2-4.500 5.500-4C28 8 28 18 16 27Z'],draw:['Draw','M6 26l2-6L22 6l4 4L12 24ZM19 9l4 4'],word:['Word','M6 8h20M16 8v18M11 26h10']}
export const label=(k:Kind)=>G[k][0]
export const glyph=(k:Kind)=>`<svg viewBox="0 0 32 32" aria-hidden="true"><path d="${G[k][1]}"/></svg>`
export const path=(k:Kind)=>G[k][1]
