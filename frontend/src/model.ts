export interface Product { id:string; name:string; category:string; code:string; price:number; promo:number; available:boolean; image:string; vehicles:string[]; photos?:string[]; description?:string; brand?:string; kind?:string; }
export const products:Product[]=[
{id:'p1',name:'Filtro de aceite',category:'Filtros',code:'DEMO-F01',price:40,promo:35,available:true,image:'/images/filter.svg',vehicles:['Toyota Corolla 2014–2019']},
{id:'p2',name:'Aceite de motor 10W-40',category:'Lubricantes',code:'DEMO-L01',price:95,promo:0,available:true,image:'/images/oil.svg',vehicles:['Consultar manual del vehículo']},
{id:'p3',name:'Pastillas de freno',category:'Frenos',code:'DEMO-F02',price:75,promo:0,available:true,image:'/images/brake.svg',vehicles:['Hyundai Accent 2012–2017']},
{id:'p4',name:'Bujías de encendido',category:'Encendido',code:'DEMO-E01',price:60,promo:0,available:false,image:'/images/plug.svg',vehicles:['Nissan Sentra — confirmar año']}
];
export const price=(p:Product)=>p.promo>0&&p.promo<p.price?p.promo:p.price;
export const money=(n:number)=>`S/ ${n.toFixed(2)}`;
export const categories=['Todos',...new Set(products.map(p=>p.category))];
