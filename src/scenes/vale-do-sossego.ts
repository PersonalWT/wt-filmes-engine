import * as THREE from "three";
import { createDonaAlziraBlockout } from "../characters/dona-alzira";

export function createValeDoSossego(): { scene: THREE.Scene; character: THREE.Group } {
  const scene = new THREE.Scene();
  scene.name = "vale-do-sossego-blockout";
  scene.background = new THREE.Color(0xb8d3e0);
  scene.fog = new THREE.Fog(0xb8d3e0, 18, 42);

  const ground = new THREE.Mesh(new THREE.PlaneGeometry(80, 80), new THREE.MeshStandardMaterial({ color: 0x718c58, roughness: 1 }));
  ground.rotation.x = -Math.PI / 2;
  ground.receiveShadow = true;
  scene.add(ground);

  const house = new THREE.Group();
  house.name = "casa-blockout";
  const wall = new THREE.Mesh(new THREE.BoxGeometry(5, 3, 4), new THREE.MeshStandardMaterial({ color: 0xd6bd91 }));
  wall.position.set(0, 1.5, -7);
  wall.castShadow = true;
  wall.receiveShadow = true;
  house.add(wall);
  const roof = new THREE.Mesh(new THREE.ConeGeometry(3.8, 2, 4), new THREE.MeshStandardMaterial({ color: 0x8b5140 }));
  roof.position.set(0, 4, -7);
  roof.rotation.y = Math.PI / 4;
  roof.castShadow = true;
  house.add(roof);
  scene.add(house);

  for (let i = 0; i < 7; i += 1) {
    const trunk = new THREE.Mesh(new THREE.CylinderGeometry(0.18, 0.24, 1.8), new THREE.MeshStandardMaterial({ color: 0x76543b }));
    const crown = new THREE.Mesh(new THREE.IcosahedronGeometry(1.1, 1), new THREE.MeshStandardMaterial({ color: 0x52784b }));
    const x = (i % 4) * 5 - 9;
    const z = -13 - Math.floor(i / 4) * 5;
    trunk.position.set(x, 0.9, z);
    crown.position.set(x, 2.3, z);
    trunk.castShadow = true;
    crown.castShadow = true;
    scene.add(trunk, crown);
  }

  const character = createDonaAlziraBlockout();
  character.position.set(-2, 0, 1);
  scene.add(character);

  scene.add(new THREE.HemisphereLight(0xffffff, 0x64734d, 2));
  const sun = new THREE.DirectionalLight(0xffe2b8, 3);
  sun.position.set(-6, 12, 8);
  sun.castShadow = true;
  sun.shadow.mapSize.set(1024, 1024);
  scene.add(sun);

  return { scene, character };
}
