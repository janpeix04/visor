import { defineConfig } from '@hey-api/openapi-ts';

export default defineConfig({
	input: 'http://localhost:8000/openapi.json',
	output: {
		path: 'src/lib/client',
		tsConfigPath: 'off',
		postProcess: ['prettier']
	},
	plugins: [
		{
			name: '@hey-api/client-fetch',
			runtimeConfigPath: './src/lib/openapi-ts.runtime.ts'
		}
	]
});
