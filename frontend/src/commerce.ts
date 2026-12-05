export type Delivery='pickup'|'local'|'national';
export type Status='requested'|'awaiting_payment'|'review'|'paid'|'preparing'|'ready'|'shipped'|'delivered'|'expired'|'rejected';
export type Line={id:string;name:string;quantity:number;unit:number};
export type Address={name:string;phone:string;address:string;reference:string;destination:string};
export type Order={id:string;owner:string;created:number;lines:Line[];delivery:Delivery;address:Address;status:Status;fee:number|null;confirmedAt?:number;method?:string;operation?:string;receipt?:string;tracking?:string};
export const subtotal=(o:Order)=>o.lines.reduce((sum,l)=>sum+Math.round(l.unit*100)*l.quantity,0)/100;
export const totalDue=(o:Order)=>o.fee===null?null:Math.round((subtotal(o)+o.fee)*100)/100;
export const statusLabel:Record<Status,string>={requested:'Por confirmar',awaiting_payment:'Pendiente de pago',review:'Pago en revisión',paid:'Pago verificado',preparing:'En preparación',ready:'Listo para recojo',shipped:'Enviado',delivered:'Entregado',expired:'Vencido',rejected:'Comprobante rechazado'};
export function effectiveStatus(o:Order,now=Date.now()):Status {return (o.status==='awaiting_payment'||o.status==='rejected')&&o.confirmedAt!==undefined&&now>=o.confirmedAt+86400000?'expired':o.status;}
export function confirmOrder(o:Order,fee:number,now=Date.now()):Order{if(o.status!=='requested'||!Number.isFinite(fee)||fee<0)throw Error('Confirmación inválida');return {...o,fee:o.delivery==='local'?Math.round(fee*100)/100:0,status:'awaiting_payment',confirmedAt:now};}
export function submitPayment(o:Order,method:string,operation:string,receipt:string,now=Date.now()):Order{if(!['awaiting_payment','rejected'].includes(effectiveStatus(o,now))||totalDue(o)===null||!['Yape','Plin','Transferencia'].includes(method)||!operation.trim()||!receipt)throw Error('Pago no habilitado o comprobante incompleto.');return {...o,method,operation:operation.trim(),receipt,status:'review'};}
export const validPhone=(v:string)=>/^9\d{8}$/.test(v.trim());
export function validAddress(a:Address,d:Delivery){return !!a.name.trim()&&validPhone(a.phone)&&(d==='pickup'||!!a.address.trim()&&!!a.destination.trim());}
