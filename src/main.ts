import * as THREE from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";
import { createValeDoSossego } from "./scenes/vale-do-sossego";
import "./styles.css";

const mount = document.querySelector<HTMLDivElement>("#viewport");
if (!mount) throw new Error("Viewport #viewport não encontrado.");

const { scene, character } = createValeDoSossego();
const camera = new THREE.PerspectiveCamera(42, 1, 0.1, 100);
camera.position.set(10, 7, 14);

const renderer = new THREE.WebGLRenderer({ antialias: true, powerPreference: "high-performance" });
renderer.setPixelRatio(Math.min(window.devicePixelRatio, 1.75));
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
mount.appendChild(renderer.domElement);

const controls = new OrbitControls(camera, renderer.domElement);
controls.target.set(0, 1.2, -4);
controls.enableDamping = true;
controls.maxPolarAngle = Math.PI * 0.48;
controls.minDistance = 5;
controls.maxDistance = 28;

const resize = () => {
  const width = mount.clientWidth;
  const height = mount.clientHeight;
  if (width === 0 || height === 0) return;
  camera.aspect = width / height;
  camera.updateProjectionMatrix();
  renderer.setSize(width, height);
};
const observer = new ResizeObserver(resize);
observer.observe(mount);
resize();

const clock = new THREE.Clock();
renderer.setAnimationLoop(() => {
  character.position.y = Math.sin(clock.getElapsedTime() * 1.8) * 0.025;
  controls.update();
  renderer.render(scene, camera);
});

window.addEventListener("beforeunload", () => {
  observer.disconnect();
  renderer.setAnimationLoop(null);
  controls.dispose();
  renderer.dispose();
});
