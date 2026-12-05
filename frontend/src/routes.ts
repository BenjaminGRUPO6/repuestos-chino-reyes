export type Route='home'|'catalog'|'favorites'|'admin'|'orders'|'account';
export function parseRoute(hash:string):Route{switch(hash){case '#/admin':return 'admin';case '#catalogo':case '#/catalogo':return 'catalog';case '#/favoritos':return 'favorites';case '#/pedidos':return 'orders';case '#/cuenta':return 'account';default:return 'home'}}
