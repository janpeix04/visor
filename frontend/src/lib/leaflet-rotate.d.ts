// leaflet-rotate ships no types: declare the bits of its API we use.
declare module 'leaflet' {
	interface MapOptions {
		rotate?: boolean;
		bearing?: number;
		rotateControl?: boolean;
		shiftKeyRotate?: boolean;
		touchRotate?: boolean;
		pitchDrag?: boolean;
	}

	namespace control {
		function rotate(options?: {
			position?: ControlPosition;
			closeOnZeroBearing?: boolean;
			visualizePitch?: boolean;
		}): Control;
	}

	interface Map {
		getBearing(): number;
		setBearing(bearing: number, options?: { animate?: boolean; duration?: number }): void;
		resetNorth(options?: { animate?: boolean; duration?: number }): this;
	}
}

export {};
