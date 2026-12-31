import {createHash} from 'crypto'; import fs from 'fs'
const h=createHash('sha256');for(const f of fs.readdirSync('public/cities').sort())h.update(fs.readFileSync('public/cities/'+f))
const hashed=f=>createHash('sha256').update(fs.readFileSync(f)).digest('hex').slice(0,10)
export default {define:{SHOW_FILE:JSON.stringify(hashed('public/show.m4a')),CITY_FILES:JSON.stringify(h.digest('hex').slice(0,10))}}
