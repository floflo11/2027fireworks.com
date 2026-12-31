// The midnight music as data. tools/anthem.mjs plays it with an orchestra; show.ts puts a firework on every note.
/** "Auld Lang Syne" (traditional, public domain): sixteen bars of [semitones above D, beats]. The tune starts on the beat before. */
export const AULD:[number,number][][]=[
  [[0,1.5],[0,.5],[0,1],[4,1]],[[2,1.5],[0,.5],[2,1],[4,1]],[[0,1.5],[0,.5],[4,1],[7,1]],[[9,3],[9,1]],
  [[7,1.5],[4,.5],[4,1],[0,1]],[[2,1.5],[0,.5],[2,1],[4,1]],[[0,1.5],[-3,.5],[-3,1],[-5,1]],[[0,3],[9,1]],
  [[7,1.5],[4,.5],[4,1],[0,1]],[[2,1.5],[0,.5],[2,1],[9,1]],[[7,1.5],[4,.5],[4,1],[7,1]],[[9,3],[9,1]],
  [[7,1.5],[4,.5],[4,1],[0,1]],[[2,1.5],[0,.5],[2,1],[4,1]],[[0,1.5],[-3,.5],[-3,1],[-5,1]],[[0,4]]]
/** Two chords a bar */
export const CHORDS='D D|A A|D D|G G|D D|A A|B G|D D|D D|A A|D D|G G|D D|A A|B G|D D'.split('|').map(b=>b.split(' '))
/** Seconds from midnight. One beat is half a second, so the countdown falls on the music. */
export const BEAT=.5,BAR=2,AT={start:-32,build:-16,one:0,calm:32,rise:48,two:64,end:96,last:104,done:112}
/** The big accents after the second verse, before the last chord */
export const HITS=[96,97.5,98,99.5,100,101,101.5,102]
/** The show closes by playing everything from `rise` again, this much later. */
export const ENCORE=188
/** Seconds into the recording for a moment in the show, or null when the orchestra rests. */
export const recordingAt=(since:number)=>since>=AT.start&&since<AT.done?since-AT.start:since>=AT.rise+ENCORE&&since<AT.done+ENCORE?since-ENCORE-AT.start:null
