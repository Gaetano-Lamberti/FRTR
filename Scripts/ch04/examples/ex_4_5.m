% Example 4.5 - constant-pressure experiment, A -> 3R with 50% inert, V/V0 = 1.40
yA0 = 0.5; VV0 = 1.40; nubar = 2;
epsA = nubar*yA0;                    % Eq. (4.12)
XA = (VV0 - 1)/epsA;
fprintf('eps_A = %.2f, X_A = %.2f, C_A/C_A0 = %.2f\n', epsA, XA, (1 - XA)/(1 + epsA*XA));
xi = (VV0 - 1)*1.0/nubar;            % basis 1 mol of feed
fprintf('via moles: xi = %.2f mol, X_A = %.2f\n', xi, xi/yA0);
