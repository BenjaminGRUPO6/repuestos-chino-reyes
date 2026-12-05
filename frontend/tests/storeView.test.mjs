import test from 'node:test';import assert from 'node:assert/strict';import {filterProducts,normalize} from '../src/storeView.ts';
const p=[{id:'1',name:'Bujías',category:'Encendido',code:'B1',price:50,promo:30,available:true,vehicles:['Toyota Corolla']},{id:'2',name:'Filtro',category:'Filtros',code:'F1',price:40,promo:0,available:false,vehicles:['Toyota Corolla']}];
test('búsqueda sin tildes y con varias palabras',()=>assert.equal(filterProducts(p,'bujias toyota','Todos',false,[],'default',false)[0].id,'1'));
test('ordena por precio efectivo',()=>assert.deepEqual(filterProducts(p,'','Todos',false,[],'low',false).map(x=>x.id),['1','2']));
test('filtra disponibilidad',()=>assert.equal(filterProducts(p,'','Todos',false,[],'default',true).length,1));
test('combina favoritos y categoría',()=>assert.equal(filterProducts(p,'','Filtros',true,['1'],'default',false).length,0));
