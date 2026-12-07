import type { EquipmentCategory } from '#lib/client/index.ts';
import type { IconName } from '#lib/utils/icons.ts';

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
