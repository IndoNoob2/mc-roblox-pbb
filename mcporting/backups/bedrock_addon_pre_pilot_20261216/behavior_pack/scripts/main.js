// Milestone 0 bootstrap stub — replaced by esbuild bundle of src/main.ts in Milestone 1+
import { system } from "@minecraft/server";
system.afterEvents.scriptEventReceive.subscribe((ev) => {
  if (ev.id === "roria_rpg:selftest") {
    console.warn("[MWTEST] PASS milestone0_bootstrap");
  }
});
