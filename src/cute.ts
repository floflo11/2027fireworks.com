// A friendly name for anyone who hasn't typed one: an animal known in the city's country.
import {hash} from './recipe'
export const MOODS=['Happy','Sleepy','Sparkly','Lucky','Fluffy','Starry','Merry','Dancing']
export const ANIMALS:Record<string,string[]>={
  sydney:['Koala','Wombat','Quokka','Kangaroo','Platypus','Kookaburra','Wallaby','Echidna'],
  tokyo:['Shiba','Tanuki','Akita','Kitsune','Koi','Sika Deer','Crane','Snow Hare'],
  shanghai:['Panda','Red Panda','Crane','Goldfish','Rabbit','Pangolin','Tiger','Duckling'],
  beijing:['Panda','Magpie','Crane','Swift','Monkey','Rabbit','Snow Tiger','Fox Cub'],
  dubai:['Camel','Falcon','Oryx','Gazelle','Sand Cat','Flamingo','Sea Turtle','Desert Fox'],
  paris:['Rooster','Poodle','Papillon','Marmot','Dormouse','Swan','Bunny','Hedgehog'],
  london:['Corgi','Hedgehog','Robin','Badger','Otter','Puffin','Squirrel','Red Fox'],
  newyork:['Bald Eagle','Raccoon','Bison','Beaver','Chipmunk','Bluebird','Moose','Black Bear'],
  sanfrancisco:['Sea Lion','Sea Otter','Pelican','Grizzly','Parrot','Coyote','Seal','Bobcat'],
  auckland:['Kiwi','Kea','Tui','Kakapo','Penguin','Dolphin','Lamb','Fantail'],
  seoul:['Tiger','Magpie','Jindo','Sapsali','Rabbit','Sika Deer','Crane','Otter'],
  taipei:['Black Bear','Bulbul','Sika Deer','Pangolin','Butterfly','Civet','Firefly','Macaque'],
  chongqing:['Red Panda','Panda','Langur','Pheasant','Sturgeon','Takin','Magpie','Golden Cat'],
  hongkong:['Dolphin','Egret','Songbird','Goldfish','Porcupine','Gecko','Black Kite','Tree Frog'],
  singapore:['Otter','Merlion','Hornbill','Sunbird','Colugo','Mousedeer','Tapir','Oriole'],
  mumbai:['Peacock','Elephant','Flamingo','Tiger','Mongoose','Parakeet','Leopard','Chital'],
  istanbul:['Street Cat','Kangal','Seagull','Hoopoe','Angora','Stork','Dolphin','Van Cat'],
  cairo:['Camel','Ibis','Sphinx','Fennec','Mau Cat','Scarab','Falcon','Gazelle'],
  rome:['Wolf Cub','Bee','Marmot','Ibex','Porcupine','Starling','Cat','Bear Cub'],
  rio:['Toucan','Capybara','Macaw','Marmoset','Sloth','Coati','Jaguar','Tamarin'],
  toronto:['Beaver','Moose','Blue Jay','Loon','Raccoon','Polar Bear','Goose','Caribou'],
  chicago:['Cardinal','Bison','Coyote','Monarch','Heron','Falcon','Deer','Bear Cub']}
/** Same person, same city, same name every visit. */
export const cuteName=(city:string,id:string)=>{const a=ANIMALS[city]??['Firefly'],h=hash(id+city);return `${MOODS[(h>>>8)%MOODS.length]} ${a[(h>>>16)%a.length]}`}
