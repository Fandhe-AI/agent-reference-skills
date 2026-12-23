# AudioAnalyser

Can be used to analyse audio data.

## Signature / Usage

```js
// create an AudioListener and add it to the camera
const listener = new THREE.AudioListener();
camera.add( listener );
// create an Audio source
const sound = new THREE.Audio( listener );
// load a sound and set it as the Audio object's buffer
const audioLoader = new THREE.AudioLoader();
audioLoader.load( 'sounds/ambient.ogg', function( buffer ) {
	sound.setBuffer( buffer );
	sound.setLoop(true);
	sound.setVolume(0.5);
	sound.play();
});
// create an AudioAnalyser, passing in the sound and desired fftSize
const analyser = new THREE.AudioAnalyser( sound, 32 );
// get the average magnitude of the frequency data
const data = analyser.getAverageFrequency();

// constructor signature
// new AudioAnalyser( audio : Audio, fftSize : number )
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `audio` | Audio | The audio to analyze |
| `fftSize` | number | Window size in samples used when performing a Fast Fourier Transform (FFT) to get frequency domain data. Default `2048` |

Constructor parameters above; instance properties below.

Properties:

| Name | Type | Description |
|------|------|-------------|
| `.analyser` | AnalyserNode | The native analyser node used to compute the frequency data |
| `.data` | Uint8Array | Holds the analyzed data |

## Methods

| Method | Returns | Description |
|--------|---------|-------------|
| `getAverageFrequency()` | number | Average of the frequency data returned by `getFrequencyData` (mean magnitude across all frequency bins), in the range `[0, 255]` |
| `getFrequencyData()` | Uint8Array | Frequency data; each item is an unsigned byte in `[0, 255]`, linearly mapped from `analyser.minDecibels` to `analyser.maxDecibels`. Item `k` represents the frequency `k * sampleRate / fftSize`, spread linearly from `0` up to just below half the sample rate |

## Notes

- Source: https://threejs.org/docs/pages/AudioAnalyser.html (three.js r188, `src/audio/AudioAnalyser.js`)

## Related

- [Audio](./Audio.md)
- [AudioListener](./AudioListener.md)
