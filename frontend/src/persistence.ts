import {useEffect,useState} from 'react';
export function useStored<T>(key:string,initial:T){
 const [value,setValue]=useState<T>(()=>{try{const raw=localStorage.getItem('cr-alpha2:'+key);return raw===null?initial:JSON.parse(raw) as T}catch{return initial}});
 useEffect(()=>{try{localStorage.setItem('cr-alpha2:'+key,JSON.stringify(value))}catch{ /* browser storage unavailable */ }},[key,value]);
 return [value,setValue] as const;
}
