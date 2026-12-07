import React from "react";
import { Composition } from "remotion";
import { HansHedtoftShort, HANS_HEDTOFT_FRAMES } from "./videos/hans-hedtoft/Bridge";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="HansHedtoftShort" component={HansHedtoftShort} durationInFrames={HANS_HEDTOFT_FRAMES} fps={30} width={1080} height={1920} />
  </>
);
