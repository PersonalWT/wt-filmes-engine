import * as THREE from "three";

/**
 * Blockout técnico temporário.
 * Não representa a aparência oficial aprovada da personagem.
 * Substituir após importar referência individual e ficha técnica do Base44.
 */
export function createDonaAlziraBlockout(): THREE.Group {
  const root = new THREE.Group();
  root.name = "dona-alzira-blockout";
  const skin = new THREE.MeshStandardMaterial({ color: 0xc98f70, roughness: 0.92 });
  const clothes = new THREE.MeshStandardMaterial({ color: 0x806b91, roughness: 0.95 });
  const hair = new THREE.MeshStandardMaterial({ color: 0x77716b, roughness: 1 });
  const shoes = new THREE.MeshStandardMaterial({ color: 0x292929, roughness: 0.8 });

  const block = (name: string, size: [number, number, number], material: THREE.Material, position: [number, number, number]) => {
    const mesh = new THREE.Mesh(new THREE.BoxGeometry(...size), material);
    mesh.name = name;
    mesh.position.set(...position);
    mesh.castShadow = true;
    mesh.receiveShadow = true;
    root.add(mesh);
  };

  block("torso-placeholder", [0.72, 0.9, 0.42], clothes, [0, 1.05, 0]);
  block("head-placeholder", [0.48, 0.52, 0.44], skin, [0, 1.82, 0]);
  block("hair-placeholder", [0.52, 0.2, 0.48], hair, [0, 2.15, -0.015]);
  block("eye-left-placeholder", [0.055, 0.045, 0.025], shoes, [-0.11, 1.88, 0.225]);
  block("eye-right-placeholder", [0.055, 0.045, 0.025], shoes, [0.11, 1.88, 0.225]);
  block("arm-left-placeholder", [0.18, 0.75, 0.2], clothes, [-0.47, 1.08, 0]);
  block("arm-right-placeholder", [0.18, 0.75, 0.2], clothes, [0.47, 1.08, 0]);
  block("leg-left-placeholder", [0.23, 0.62, 0.25], shoes, [-0.19, 0.31, 0]);
  block("leg-right-placeholder", [0.23, 0.62, 0.25], shoes, [0.19, 0.31, 0]);

  root.userData.stage = "blockout";
  root.userData.characterId = "dona-alzira";
  return root;
}
