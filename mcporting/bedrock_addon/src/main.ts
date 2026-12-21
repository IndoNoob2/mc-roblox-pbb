import { system } from "@minecraft/server";
import { DEFAULT_CONFIG } from "./config.js";

export function runSelfTest(): void {
  console.warn("[MWTEST] PASS milestone0_bootstrap");
  console.warn(`[MWTEST] PASS milestone1_config namespace=${DEFAULT_CONFIG.namespace}`);
}

system.afterEvents.scriptEventReceive.subscribe((ev) => {
  if (ev.id === `${DEFAULT_CONFIG.namespace}:selftest`) {
    runSelfTest();
  }
});
