# Shared motion test: two detectors, one hidden set (rules fixed 22 December 2026, before the images were made)
**Question.** When motion is put into a radar image before any look is formed, on what kind of ground, at what size and frequency does it survive, and can it be found without being told where it is?

**Images.** 144 complex images of 256 x 256 pixels, eight for each of nine cells on two backgrounds (synthetic speckle; real ground around Giza from the Capella scene of 4 October 2024, control windows only). Code: `src/shared_motion_test.py`. The random seed comes from the operating system and is stored only in the key.

| Cell | What moves | Direction | Amplitude | Cycles per collect |
|---|---|---|---|---|
| empty | nothing | | | |
| still_point | bright point, still | | | |
| point_az_0.4px_3.2 | bright point | azimuth | 0.4 px | 3.2 |
| point_az_2px_2.5 | bright point | azimuth | 2 px | 2.5 |
| point_az_2px_3.2 | bright point | azimuth | 2 px | 3.2 |
| point_az_2px_6 | bright point | azimuth | 2 px | 6 |
| point_rg_0.4px_3.2 | bright point | range | 0.4 px | 3.2 |
| ground_az_2px_2.5 | a disc of the ground itself, radius 28 px | azimuth | 2 px | 2.5 |
| ground_az_2px_3.2 | the same | azimuth | 2 px | 3.2 |

Motion along the line of sight appears as a shift in azimuth. The range cell is kept because detector B was built on it; ground motion of 0.4 range pixels is not realistic. The bright points are 15 or 30 times the background.

**Detectors.** A: `src/shared_motion_detector.py`, frozen with this document. B: an independent implementation by a second analyst, frozen beforehand (manifest SHA-256 c9e151800b6ec89a39639a0334cdde26fb136e42e642d9d07d417d7dbad603d8). Neither is changed after the images are made.

**Answers.** One row per image: place, frequency, moving or not. *Said*: called moving. *Found*: also within 12 pixels of the centre. *Right frequency*: also within 0.5 cycle.

**Reading.** False alarms are the calls on empty and still_point (32 images); a detector with more than 6 is not credited with finds. A cell counts as recovered when 6 or more of its 8 images are found. On the ground cells the prediction from tests T and X is that neither detector recovers any.

*Development.* Three designs of detector A were tried on practice images with other seeds. The third (follow bright objects) is the one frozen; the first two found almost nothing.

**Record.** Images made after this document and detector A were committed. SHA-256: key 3ad879388886eb64cfb5ca421f45ba05440769ea4e86665379a247c4c1c1cfb2; image archive bfba3097790e8a19ee76fbeb74705d96c714f91fd17ace8bb8220bcf4e3773b3; answers of detector A, unscored, 71d5af361b54898acf764b90f9d2478ea8d890967008f4022f46a10e58e32be4.
