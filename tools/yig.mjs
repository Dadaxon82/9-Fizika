// Laboratoriya dasturini bitta oddiy skriptga yig‘adi: sahifa file:// dan ham, internetsiz ham ochiladi.
import { build } from 'esbuild';
await build({ entryPoints: ['src/lab-1-1.ts'], outfile: 'js/lab-1-1.js', bundle: true, minify: true, format: 'iife', target: 'es2020', legalComments: 'eof', logLevel: 'info' });
await build({ entryPoints: ['src/topshiriq.ts'], outfile: 'js/topshiriq-1-1.js', bundle: true, minify: true, format: 'iife', target: 'es2020', legalComments: 'eof', logLevel: 'info' });
await build({ entryPoints: ['src/mavzu.ts'], outfile: 'js/mavzu-kit.js', bundle: true, minify: true, format: 'iife', target: 'es2020', legalComments: 'eof', logLevel: 'info' });
