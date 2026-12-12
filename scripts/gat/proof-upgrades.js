// Run offline with pg-mem. No external services or credentials.
'use strict';
require('./proof-greens')().catch(error=>{console.error(error);process.exitCode=1;});
