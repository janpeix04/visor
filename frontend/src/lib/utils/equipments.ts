import type { EquipmentCategory, EquipmentType } from '#lib/client/index.ts';
import type { IconName } from '#lib/utils/icons.ts';
import { m } from '#lib/paraglide/messages.js';

export const categoryStyles: Record<EquipmentCategory, { icon: IconName; color: string }> = {
	Social: { icon: 'users', color: '#db2777' },
	Administración: { icon: 'landmark', color: '#1d4ed8' },
	Cultural: { icon: 'book', color: '#7c3aed' },
	Deportivo: { icon: 'balls', color: '#ea580c' },
	Sanitario: { icon: 'plus', color: '#dc2626' },
	'Servicios urbanos': { icon: 'wrench', color: '#57534e' },
	Movilidad: { icon: 'parking', color: '#0284c7' },
	Seguridad: { icon: 'shield', color: '#1e3a8a' },
	Educativo: { icon: 'graduation', color: '#ca8a04' },
	Comercio: { icon: 'cart', color: '#0d9488' },
	'Espacio público': { icon: 'tree', color: '#16a34a' },
	Otro: { icon: 'pin', color: '#6b7280' }
};

export const categoryLabels: Record<EquipmentCategory, () => string> = {
	Social: () => m.social(),
	Administración: () => m.administration(),
	Cultural: () => m.cultural(),
	Deportivo: () => m.sports(),
	Sanitario: () => m.health(),
	'Servicios urbanos': () => m.urban_services(),
	Movilidad: () => m.mobility(),
	Seguridad: () => m.security(),
	Educativo: () => m.education(),
	Comercio: () => m.commerce(),
	'Espacio público': () => m.public_space(),
	Otro: () => m.other()
};

export const typeLabels: Record<EquipmentType, () => string> = {
	'Centro de mayores': () => m.senior_center(),
	'Ayuntamiento / Atención ciudadana': () => m.town_hall_citizen_services(),
	'Servicios sociales': () => m.social_services(),
	'Oficina técnica municipal': () => m.municipal_technical_office(),
	'Archivo municipal': () => m.municipal_archive(),
	Biblioteca: () => m.library(),
	'Campo de fútbol': () => m.football_field(),
	'Campo de golf': () => m.golf_course(),
	'Centro de atención primaria': () => m.primary_care_center(),
	'Centro cultural': () => m.cultural_center(),
	Cementerio: () => m.cemetery(),
	'Punto limpio': () => m.recycling_center(),
	'Gestión tributaria': () => m.tax_office(),
	'Oficina parque natural': () => m.natural_park_office(),
	Aparcamiento: () => m.parking(),
	Pabellón: () => m.sports_hall(),
	Gimnasio: () => m.gym(),
	'Pistas de petanca': () => m.petanque_courts(),
	'Policía local': () => m.local_police(),
	'Escola publica infantil i primaria': () => m.public_nursery_and_primary_school(),
	Oci: () => m.leisure(),
	'Escuela privada': () => m.private_school(),
	'Escola publica secundaria': () => m.public_secondary_school(),
	'Espacio joven': () => m.youth_center(),
	Piscina: () => m.swimming_pool(),
	Deportes: () => m.sports_facility(),
	Supermercado: () => m.supermarket(),
	Farmacia: () => m.pharmacy(),
	Mercado: () => m.market(),
	Plaza: () => m.square(),
	Otro: () => m.other()
};
