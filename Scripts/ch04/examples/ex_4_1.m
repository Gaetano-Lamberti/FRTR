% Example 4.1 - unmeasured concentrations from the invariants
t  = [0 .5 1 1.5 2 3 4 6 8 10]';
CA = [1 .806 .663 .571 .493 .381 .287 .173 .107 .065]';
CB = [1 .811 .711 .640 .598 .552 .530 .498 .480 .477]';
CC = [0 .185 .258 .293 .292 .263 .231 .178 .140 .121]';
nu = [-1 0; -1 1; 1 -2; 0 1];        % A, B, C, D
C0 = [1 1 0 0]';
m  = [1 3];                          % measured species: A, C
fprintf('det(nu_m) = %g\n', det(nu(m,:)))
xi = nu(m,:) \ ([CA CC]' - C0(m));   % xi/V, 2 x N
C  = C0 + nu*xi;                     % all species
fprintf(' %.3f', xi(1,:)), disp(' ')           % xi1/V
fprintf(' %.3f', C(4,:)), disp(' ')            % CD
fprintf('max |CB,calc - CB,meas| = %.3f\n', max(abs(C(2,:)' - CB)))
